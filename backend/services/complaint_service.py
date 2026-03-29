from database.mongodb import complaints_collection
from bson import ObjectId
from datetime import datetime

async def create_complaint(data: dict):
    data["status"] = "PENDING"
    data["created_at"] = datetime.utcnow()
    data["updated_at"] = datetime.utcnow()
    result = await complaints_collection.insert_one(data)
    return str(result.inserted_id)

async def update_complaint_status(complaint_id: str, status: str, assigned_to=None, approved_by=None):
    update_data = {"status": status, "updated_at": datetime.utcnow()}
    if assigned_to:
        update_data["assigned_to"] = ObjectId(assigned_to)
    if approved_by:
        update_data["approved_by"] = ObjectId(approved_by)
    await complaints_collection.update_one({"_id": ObjectId(complaint_id)}, {"$set": update_data})
