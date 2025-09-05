from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/ping")
def ping():
    return {"message": "pong"}

class EchoRequest(BaseModel):
    message: str

@app.post("/echo")
def echo(data: EchoRequest):
    return {"echo": data.message}
