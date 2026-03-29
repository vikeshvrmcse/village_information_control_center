from database.mongodb import users_collection
from core.security import hash_password
from bson import ObjectId

async def create_user(user_data: dict):
    existing = await users_collection.find_one({"mobile_number": user_data["mobile_number"]})
    if existing:
        return None, "User already exists"
    
    user_data["password_hash"] = hash_password(user_data.pop("password"))
    user_data["is_active"] = True
    user_data["is_verified"] = False
    result = await users_collection.insert_one(user_data)
    return str(result.inserted_id), None

async def get_user_by_id(user_id: str):
    return await users_collection.find_one({"_id": ObjectId(user_id)})
