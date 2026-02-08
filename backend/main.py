from fastapi import FastAPI, UploadFile
from ai import ask_case_ai
from ingest import ingest_text

app = FastAPI()

@app.post("/cases/{case_id}/ask")
def ask(case_id: int, q: str):
    return {"answer": ask_case_ai(case_id, q)}

@app.post("/cases/{case_id}/upload")
async def upload(case_id: int, file: UploadFile):
    text = (await file.read()).decode()
    ingest_text(case_id, text)
    return {"status": "uploaded"}
