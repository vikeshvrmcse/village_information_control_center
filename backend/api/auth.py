from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from random import randint
from database.mongodb import users_collection
from core.security import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])

# Temporary in-memory OTP store
otp_store = {}

class OTPRequest(BaseModel):
    mobile_number: str

class OTPVerify(BaseModel):
    mobile_number: str
    otp: str

# Send OTP
@router.post("/send-otp")
async def send_otp(data: OTPRequest):
    otp = str(randint(100000, 999999))
    otp_store[data.mobile_number] = otp
    # TODO: Integrate SMS gateway
    print(f"OTP for {data.mobile_number} is {otp}")
    return {"message": "OTP sent successfully"}

# Verify OTP and return JWT
@router.post("/verify-otp")
async def verify_otp(data: OTPVerify):
    if data.mobile_number not in otp_store or otp_store[data.mobile_number] != data.otp:
        raise HTTPException(status_code=400, detail="Invalid OTP")
    
    user = await users_collection.find_one({"mobile_number": data.mobile_number})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Mark user verified
    await users_collection.update_one({"_id": user["_id"]}, {"$set": {"is_verified": True}})

    access_token = create_access_token({
        "user_id": str(user["_id"]),
        "role": user["role"],
        "village_id": str(user["village_id"])
    })

    # Remove OTP from store
    otp_store.pop(data.mobile_number, None)

    return {"access_token": access_token, "token_type": "bearer"}
