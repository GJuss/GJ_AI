from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
import requests
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "gj-gemma-local"

@app.post("/api/chat")
async def chat(request: Request):
    body = await request.json()

    payload = {
        "model": MODEL_NAME,
        "messages": body.get("messages", []),
        "stream": True
    }

    def stream_response():
        with requests.post(OLLAMA_URL, json=payload, stream=True) as r:
            for line in r.iter_lines():
                if not line:
                    continue

                data = json.loads(line.decode("utf-8"))

                if "message" in data:
                    yield data["message"]["content"]

    return StreamingResponse(stream_response(), media_type="text/plain")
