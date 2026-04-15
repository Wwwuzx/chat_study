from email import message

import fastapi
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from lim import chat_with_qwen
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 开发阶段先全放开
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    messages: list

@app.post("/chat")
def chat(request: ChatRequest):
    if not request.messages:
        raise fastapi.HTTPException(status_code=400, detail="message is required")
    def generate():
        for chunk in chat_with_qwen(request.messages):
            yield chunk
    return StreamingResponse(generate(), media_type="text/plain")
