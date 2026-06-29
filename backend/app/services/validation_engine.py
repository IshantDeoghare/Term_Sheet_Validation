from datetime import datetime
from app.repositories.validation_repository import ValidationRepository
from app.schemas.validation import ValidationResult
from app.validators.term_sheet_validator import TermSheetValidator
from app.services.master_sheet_service import MasterSheetService

FIELDS = [
    'trade_id',
    'counterparty',
    'trade_date',
    'settlement_date',
    'currency',
    'notional',
    'interest_rate',
    'maturity_date',
    'product_type',
    'underlying_asset',
    'broker',
]

DATE_FIELDS = {'trade_date', 'settlement_date', 'maturity_date'}
NUMERIC_FIELDS = {'notional', 'interest_rate'}
CURRENCY_FIELDS = {'currency'}

class ValidationEngine:
    def __init__(self) -> None:
        self.master_service = MasterSheetService()
        self.validator = TermSheetValidator()
        self.repository = ValidationRepository()

    async def validate_document(self, extracted_json: dict[str, str], session, document_id: int) -> ValidationResult:
        expected_values = self.master_service.load_expected_values(extracted_json.get('trade_id'))
        field_results = []
        pass_count = 0

        for field in FIELDS:
            expected = expected_values.get(field, '')
            actual = str(extracted_json.get(field, '') or '').strip()

            if field in DATE_FIELDS:
                result = self.validator.compare_date(expected, actual)
            elif field in NUMERIC_FIELDS:
                result = self.validator.compare_numeric(expected, actual)
            elif field in CURRENCY_FIELDS:
                result = self.validator.compare_currency(expected, actual)
            else:
                result = self.validator.compare_string(expected, actual)

            field_results.append({
                'field': field,
                **result,
            })
            if result['status'] == 'pass':
                pass_count += 1

        overall_status = 'pass' if pass_count == len(field_results) else 'fail'
        confidence_score = round(sum(item['confidence'] for item in field_results) / len(field_results), 2)
        summary = f'{pass_count} of {len(field_results)} fields passed.'

        validation_result = ValidationResult(
            document_id=document_id,
            overall_status=overall_status,
            summary=summary,
            confidence_score=confidence_score,
            processing_time_seconds=0.0,
            fields=field_results,
            created_at=datetime.utcnow(),
        )

        await self.repository.create(
            session=session,
            document_id=document_id,
            trade_id=extracted_json.get('trade_id', ''),
            status=overall_status,
            summary=summary,
            confidence_score=confidence_score,
            validation_payload=extracted_json,
            fields=field_results,
        )

        return validation_result
