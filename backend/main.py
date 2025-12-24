from fastapi import FastAPI
from pydantic import BaseModel
from executor import run_code

app = FastAPI()

class CodeRequest(BaseModel):
    language: str
    code: str
    input: str = ""

@app.post("/run")
def run(req: CodeRequest):
    output, error = run_code(req.language, req.code, req.input)
    return {
        "output": output,
        "error": error
    }
