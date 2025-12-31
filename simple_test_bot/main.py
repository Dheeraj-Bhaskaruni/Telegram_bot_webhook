from fastapi import FastAPI, Request
import os

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Simple Test Bot is Running!"}

@app.get("/health")
def health():
    """Health check endpoint for cPanel deployment verification."""
    return {"status": "ok", "app": "simple_test_bot", "env": os.environ.get("PUBLIC_BASE_URL", "not_set")}

@app.post("/integrations/telegram/setup")
def setup_webhook():
    """Mock setup to verify routing works."""
    base_url = os.environ.get("PUBLIC_BASE_URL")
    return {
        "status": "mock_setup_complete",
        "webhook_url": f"{base_url}/integrations/telegram/webhook" if base_url else "no_base_url_set"
    }

@app.post("/integrations/telegram/webhook")
async def telegram_webhook(request: Request):
    """Mock webhook receiver to verify Telegram can hit us."""
    data = await request.json()
    print(f"Received webhook: {data}")
    return {"status": "received"}
