import os
import datetime
import json
import shutil
import sys
from enum import Enum
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException, Query, BackgroundTasks, Response
import dotenv

# 1. Carrega as configurações
dotenv.load_dotenv()

# 2. Configura os caminhos para que o Python ache a pasta 'src'
root = Path(__file__).resolve().parent
sys.path.append(str(root)) # Adiciona a raiz ao path para encontrar 'src'

# Importa o seu Mock Service
from src.bridge.service import MaintenanceReportService

# Define onde os arquivos serão salvos
output_dir = root / "data" / "outputs"
output_dir.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="Asset Analytics API Wrapper")

class OutputFormat(str, Enum):
    json = "json"
    csv = "csv"

def cleanup_output(folder_path: str):
    """Remove arquivos temporários após o envio da resposta."""
    folder = Path(folder_path)
    for item in folder.iterdir():
        try:
            if item.is_file(): item.unlink()
            elif item.is_dir(): shutil.rmtree(item)
        except Exception as e:
            print(f'Erro na limpeza: {e}')

@app.post("/generate-report", tags=["Reports"])
async def generate_report(
    background_tasks: BackgroundTasks,
    # Reintroduzindo os parâmetros opcionais
    client_id: Optional[str] = Query(None, description="ID único do cliente"),
    category: Optional[str] = Query(None, alias="company_keyword", description="Palavra-chave da empresa/categoria"),
    start: str = Query(..., example="2024-01-01T00:00:00"),
    end: str = Query(..., example="2024-01-31T23:59:59"),
    output_format: OutputFormat = Query(OutputFormat.json)
):
    try:
        token = os.getenv("APP_EXTERNAL_API_TOKEN")
        if not token:
            raise ValueError("Token APP_EXTERNAL_API_TOKEN não configurado.")

        service = MaintenanceReportService(
            api_token=token, 
            output_root=str(output_dir)
        )

        # Limpeza preventiva antes de gerar novos
        cleanup_output(str(output_dir))

        # Agora passamos os parâmetros para o serviço (mesmo que seja o Mock)
        service.process_period(
            start_date=start,
            end_date=end,
            client_id=client_id,
            client_keyword=category # Usando o alias que definimos
        )

        # --- Lógica de retorno (JSON ou CSV) ---
        if output_format == OutputFormat.json:
            files = list(output_dir.glob("*.json"))
            if not files: raise FileNotFoundError("Falha ao localizar relatório JSON.")
            
            latest_file = max(files, key=os.path.getmtime)
            with open(latest_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            background_tasks.add_task(cleanup_output, str(output_dir))
            return data

        elif output_format == OutputFormat.csv:
            files = list(output_dir.glob("*.csv"))
            if not files: raise FileNotFoundError("Falha ao localizar relatório CSV.")
            
            latest_file = max(files, key=os.path.getmtime)
            with open(latest_file, 'r', encoding='utf-8') as f:
                content = f.read()

            background_tasks.add_task(cleanup_output, str(output_dir))
            return Response(
                content=content,
                media_type="text/csv",
                headers={"Content-Disposition": f"attachment; filename={latest_file.name}"}
            )

    except Exception as e:
        import traceback
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=f"Erro no processamento: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)