import json
import logging
import re
from typing import Any

import httpx

from app.core.config import settings

logger = logging.getLogger(__name__)

class GeminiClient:
    def __init__(self) -> None:
        self.api_key = settings.gemini_api_key
        self.endpoint = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent'
        self.max_retries = 2

    async def extract_structured_json(self, text: str) -> dict[str, Any]:
        prompt = self._build_prompt(text)
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json',
        }
        payload = {
            'model': 'gemini-2.5-flash',
            'input': prompt,
            'temperature': 0.0,
            'max_output_tokens': 1024,
        }

        for attempt in range(1, self.max_retries + 1):
            try:
                async with httpx.AsyncClient(timeout=60) as client:
                    response = await client.post(self.endpoint, json=payload, headers=headers)
                    response.raise_for_status()
                    return self._parse_response(response.text)
            except (httpx.HTTPError, json.JSONDecodeError, ValueError) as exc:
                logger.warning('Gemini attempt %s failed: %s', attempt, exc)
                if attempt == self.max_retries:
                    logger.error('Gemini extraction failed after %s attempts', attempt)
                    return self._fallback_extraction(text)
                continue

    def _build_prompt(self, text: str) -> str:
        return (
            'Analyze the following term sheet text and return ONLY valid JSON with these keys: '
            'trade_id, counterparty, trade_date, settlement_date, currency, notional, interest_rate, '
            'maturity_date, product_type, underlying_asset, broker. Do not return markdown, explanation, or any extra text. '
            'If a field is not present, output it as an empty string. Text:\n\n'
            f'{text}'
        )

    def _parse_response(self, raw_text: str) -> dict[str, Any]:
        try:
            return json.loads(raw_text)
        except json.JSONDecodeError:
            candidate = self._extract_json_payload(raw_text)
            if not candidate:
                raise ValueError('Gemini response did not contain valid JSON')
            return json.loads(candidate)

    def _extract_json_payload(self, raw_text: str) -> str | None:
        candidate = re.search(r'\{.*\}', raw_text, re.DOTALL)
        if not candidate:
            return None

        payload = candidate.group(0)
        try:
            json.loads(payload)
            return payload
        except json.JSONDecodeError:
            return None

    def _fallback_extraction(self, text: str) -> dict[str, Any]:
        # Basic regex fallback when Gemini is unavailable.
        fields = {
            'trade_id': self._extract_field(text, r'Trade ID:\s*(.+)'),
            'counterparty': self._extract_field(text, r'Counterparty:\s*(.+)'),
            'trade_date': self._extract_field(text, r'Trade Date:\s*(.+)'),
            'settlement_date': self._extract_field(text, r'Settlement Date:\s*(.+)'),
            'currency': self._extract_field(text, r'Currency:\s*(.+)'),
            'notional': self._extract_field(text, r'Notional:\s*(.+)'),
            'interest_rate': self._extract_field(text, r'Rate:\s*(.+)'),
            'maturity_date': self._extract_field(text, r'Maturity Date:\s*(.+)'),
            'product_type': self._extract_field(text, r'Product Type:\s*(.+)'),
            'underlying_asset': self._extract_field(text, r'Underlying Asset:\s*(.+)'),
            'broker': self._extract_field(text, r'Broker:\s*(.+)'),
        }
        return {k: v or '' for k, v in fields.items()}

    def _extract_field(self, text: str, pattern: str) -> str:
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group(1).strip() if match else ''
