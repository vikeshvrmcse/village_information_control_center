from random import randint
from datetime import datetime, timedelta
from core.security import hash_password, create_access_token, verify_password
from database.mongodb import users_collection
from core.config import OTP_EXPIRE_MINUTES, OTP_LENGTH, DEBUG_MODE

# In-memory OTP store: {mobile_number: {"otp": str, "expires_at": datetime}}
otp_store = {}

# Generate OTP
def generate_otp(mobile_number: str):
    otp = str(randint(10**(OTP_LENGTH-1), 10**OTP_LENGTH - 1))
    otp_store[mobile_number] = {
        "otp": otp,
        "expires_at": datetime.utcnow() + timedelta(minutes=OTP_EXPIRE_MINUTES)
    }
    if DEBUG_MODE:
        print(f"[DEBUG] OTP for {mobile_number}: {otp}")
    # TODO: integrate SMS gateway
    return otp

# Verify OTP and generate JWT
async def verify_otp_and_login(mobile_number: str, otp: str):
    record = otp_store.get(mobile_number)
    if not record:
        return None, "OTP not sent"
    
    if datetime.utcnow() > record["expires_at"]:
        otp_store.pop(mobile_number)
        return None, "OTP expired"

    if record["otp"] != otp:
        return None, "Invalid OTP"

    user = await users_collection.find_one({"mobile_number": mobile_number})
    if not user:
        return None, "User not found"

    # Mark user verified
    await users_collection.update_one({"_id": user["_id"]}, {"$set": {"is_verified": True}})

    # Generate JWT
    access_token = create_access_token({
        "user_id": str(user["_id"]),
        "role": user["role"],
        "village_id": str(user["village_id"])
    })

    otp_store.pop(mobile_number)
    return access_token, None
