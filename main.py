from fastapi import FastAPI
from pydantic import BaseModel
import inference

app = FastAPI()

class InferRequest(BaseModel):
    mood: str = "Happy"
    genre: str = "Pop"
    language: str = "English"
    n: int = 3

@app.api_route("/reset", methods=["GET", "POST"])
def reset():
    inference.reset()
    return {"status": "success"}

@app.post("/infer")
def infer(data: InferRequest):
    result = inference.predict(data.dict())
    return result
