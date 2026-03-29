from database.mongodb import villager_profiles_collection
from bson import ObjectId

async def create_villager_profile(profile_data: dict):
    result = await villager_profiles_collection.insert_one(profile_data)
    return str(result.inserted_id)

async def get_villager_profile(user_id: str):
    return await villager_profiles_collection.find_one({"user_id": ObjectId(user_id)})
