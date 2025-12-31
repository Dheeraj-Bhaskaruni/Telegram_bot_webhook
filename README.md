# Telegram Bot Deployment

This repository contains the configuration for deploying a FastAPI Telegram bot to cPanel using the `a2wsgi` adapter.

## Project Structure

```
.
├── passenger_wsgi.py       # WSGI entry point for cPanel (Passenger)
├── requirements.txt        # Python dependencies
└── simple_test_bot/        # Application package
    ├── __init__.py
    └── main.py             # FastAPI app instance
```

## Deployment Instructions

### 1. File Upload
Upload the following files to your server directory (e.g., `apps/telegram_bot`):
- `passenger_wsgi.py`
- `requirements.txt`
- `simple_test_bot/`

### 2. Dependencies
Install the required packages in your server's virtual environment:

```bash
pip install -r requirements.txt
```

### 3. Configuration
Ensure the application is configured in cPanel "Setup Python App":
- **Startup File**: `passenger_wsgi.py`
- **Entry Point**: `application`

### 4. Environment Variables
Set the following environment variables in cPanel:
- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID_ALLOWLIST`
- `PUBLIC_BASE_URL`
