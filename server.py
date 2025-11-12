from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import httpx
import os

app = FastAPI()

# Enable CORS so your frontend can talk to this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Put your API key directly here
OPENAI_API_KEY = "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"

WORKFLOW_ID = "wf_68fd2be2e6c081909ac7c3097bf1dca7003c9b99e4734184"

class RefreshRequest(BaseModel):
    currentClientSecret: str

async def create_chatkit_session(device_id: str):
    """Call OpenAI's ChatKit API to create a session"""
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://api.openai.com/v1/chatkit/sessions",
            headers={
                "Content-Type": "application/json",
                "OpenAI-Beta": "chatkit_beta=v1",
                "Authorization": f"Bearer {OPENAI_API_KEY}",
            },
            json={
                "workflow": {"id": WORKFLOW_ID},
                "user": device_id,
            },
        )
        response.raise_for_status()
        return response.json()

@app.post("/api/chatkit/start")
async def start_chatkit_session(request: Request):
    """
    Called when ChatKit needs a new client secret (first time)
    """
    # You can generate a unique device_id per user
    # For now, we'll use the client's IP or a random ID
    device_id = request.client.host if request.client else "default_user"
    
    session_data = await create_chatkit_session(device_id)
    
    return {
        "client_secret": session_data.get("client_secret")
    }

@app.post("/api/chatkit/refresh")
async def refresh_chatkit_session(refresh_request: RefreshRequest, request: Request):
    """
    Called when ChatKit needs to refresh an existing client secret
    """
    # Generate new session (ChatKit handles the refresh logic)
    device_id = request.client.host if request.client else "default_user"
    
    session_data = await create_chatkit_session(device_id)
    
    return {
        "client_secret": session_data.get("client_secret")
    }

@app.get("/")
async def root():
    return {"message": "ChatKit Backend API is running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)