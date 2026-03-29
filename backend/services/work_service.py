from database.mongodb import village_works_collection
from bson import ObjectId
from datetime import datetime

async def create_work(work_data: dict):
    work_data["status"] = "PENDING"
    work_data["progress"] = 0
    work_data["created_at"] = datetime.utcnow()
    work_data["updated_at"] = datetime.utcnow()
    result = await village_works_collection.insert_one(work_data)
    return str(result.inserted_id)

async def update_work_progress(work_id: str, progress: int, status=None):
    update_data = {"progress": progress, "updated_at": datetime.utcnow()}
    if status:
        update_data["status"] = status
    await village_works_collection.update_one({"_id": ObjectId(work_id)}, {"$set": update_data})
