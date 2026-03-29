import os
from dotenv import load_dotenv

# Load environment variables from .env file if exists
load_dotenv()

# -----------------------------
# MongoDB Configuration
# -----------------------------
MONGO_HOST = os.getenv("MONGO_HOST", "localhost")
MONGO_PORT = int(os.getenv("MONGO_PORT", 27017))
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "village_info_center")
MONGO_USER = os.getenv("MONGO_USER", "")
MONGO_PASSWORD = os.getenv("MONGO_PASSWORD", "")

if MONGO_USER and MONGO_PASSWORD:
    MONGO_URI = (
        f"mongodb://{MONGO_USER}:{MONGO_PASSWORD}"
        f"@{MONGO_HOST}:{MONGO_PORT}/{MONGO_DB_NAME}"
        f"?authSource=admin"
    )
else:
    MONGO_URI = f"mongodb://{MONGO_HOST}:{MONGO_PORT}/{MONGO_DB_NAME}"
    MONGO_URI ="mongodb://localhost:27017/"


# -----------------------------
# JWT Configuration
# -----------------------------
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "your_super_secret_key")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60))  # 1 hour

# -----------------------------
# OTP / SMS Settings
# -----------------------------
OTP_LENGTH = int(os.getenv("OTP_LENGTH", 6))
OTP_EXPIRE_MINUTES = int(os.getenv("OTP_EXPIRE_MINUTES", 5))  # OTP valid for 5 minutes
SMS_PROVIDER_API_KEY = os.getenv("SMS_PROVIDER_API_KEY", "")  # Optional: integrate SMS gateway
SMS_PROVIDER_URL = os.getenv("SMS_PROVIDER_URL", "")

# -----------------------------
# Other Settings
# -----------------------------
DEBUG_MODE = os.getenv("DEBUG_MODE", "True").lower() == "true"
