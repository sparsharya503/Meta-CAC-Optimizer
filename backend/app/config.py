import os
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from a .env file if present
class Settings:
    """
    Important configuration settings for the application.
    """
    META_ACCESS_TOKEN = os.getenv("META_ACCESS_TOKEN")
    META_AD_ACCOUNT_ID = os.getenv("META_AD_ACCOUNT_ID")
    META_APP_ID = os.getenv("META_APP_ID")
    META_APP_SECRET = os.getenv("META_APP_SECRET")
    API_VERSION = "v21.0"

settings = Settings()