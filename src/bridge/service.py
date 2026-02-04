import json
import pandas as pd
from pathlib import Path

class MaintenanceReportService:
    def __init__(self, api_token: str, output_root: str):
        self.api_token = api_token
        self.output_root = Path(output_root)

    def process_period(self, start_date, end_date, **kwargs):
        # Simula a criação de um JSON
        data = {
            "status": "success",
            "period": f"{start_date} to {end_date}",
            "data": [{"id": 1, "task": "Preventive Maintenance", "score": 95}]
        }
        
        file_path = self.output_root / "report_mock.json"
        with open(file_path, "w") as f:
            json.dump(data, f)
            
        # Simula a criação de um CSV
        df = pd.DataFrame(data["data"])
        df.to_csv(self.output_root / "report_mock.csv", index=False)
        
        print(f"Mock: Arquivos gerados em {self.output_root}")