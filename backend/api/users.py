from fastapi import APIRouter, Depends, HTTPException
from models.user import UserCreate, UserDB
from database.mongodb import users_collection
from core.security import hash_password
from core.dependencies import role_required

router = APIRouter(prefix="/users", tags=["users"])

# Create user (Only PRADHAN or SECRETARY can create users)
@router.post("/", dependencies=[Depends(role_required("PRADHAN", "SECRETARY"))])
async def create_user(user: UserCreate):
    existing = await users_collection.find_one({"mobile_number": user.mobile_number})
    if existing:
        raise HTTPException(status_code=400, detail="User already exists")
    user_dict = user.dict()
    user_dict["password_hash"] = hash_password(user.password)
    user_dict["is_active"] = True
    user_dict["is_verified"] = False
    user_dict.pop("password")
    result = await users_collection.insert_one(user_dict)
    return {"user_id": str(result.inserted_id)}
