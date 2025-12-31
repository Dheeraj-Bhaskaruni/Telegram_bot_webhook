import sys
from pathlib import Path
from a2wsgi import ASGIMiddleware

# -------------------------------------------------------------------------
# CPANEL/PASSENGER CONFIGURATION
# -------------------------------------------------------------------------

# Add current directory to path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

# Import FastAPI app
from simple_test_bot.main import app

# Create WSGI app using a2wsgi adapter
application = ASGIMiddleware(app)
