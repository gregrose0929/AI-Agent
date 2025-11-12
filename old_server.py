from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()
openai = OpenAI(api_key=os.environ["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"])
# ...existing code...
@app.post("wf_68fd2be2e6c081909ac7c3097bf1dca7003c9b99e4734184")
def create_chatkit_session():
    session = openai.chatkit.sessions.create({
      # ...
    })
    return {client_secret: session.client_secret}
