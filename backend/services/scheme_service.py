from database.mongodb import schemes_collection
from bson import ObjectId
from datetime import datetime

async def create_scheme(scheme_data: dict):
    scheme_data["created_at"] = datetime.utcnow()
    scheme_data["updated_at"] = datetime.utcnow()
    result = await schemes_collection.insert_one(scheme_data)
    return str(result.inserted_id)

async def add_beneficiary(scheme_id: str, villager_id: str):
    await schemes_collection.update_one(
        {"_id": ObjectId(scheme_id)},
        {"$addToSet": {"beneficiaries": ObjectId(villager_id)}}
    )
