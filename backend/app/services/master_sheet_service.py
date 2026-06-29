from pathlib import Path
import pandas as pd

from app.core.config import settings

class MasterSheetService:
    def __init__(self) -> None:
        self.master_path = Path(settings.master_excel_path)

    def load_expected_values(self, trade_id: str | None = None) -> dict[str, str]:
        if not self.master_path.exists():
            raise FileNotFoundError(f'Master Excel file not found at {self.master_path}')

        df = pd.read_excel(self.master_path)
        df.columns = [str(column).strip().lower() for column in df.columns]
        df = df.fillna('')

        if trade_id:
            normalized_trade_id = str(trade_id).strip().lower()
            matcher = df[df['trade_id'].astype(str).str.strip().str.lower() == normalized_trade_id]
            if not matcher.empty:
                row = matcher.iloc[0]
                return {str(col): str(row[col]).strip() for col in df.columns}

        if df.empty:
            raise ValueError('Master Excel file contains no rows')

        row = df.iloc[0]
        return {str(col): str(row[col]).strip() for col in df.columns}
