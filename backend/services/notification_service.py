from database.mongodb import notifications_collection
from bson import ObjectId
from datetime import datetime

async def send_notification(user_id: str, title: str, message: str, alert_type="INFO"):
    notification = {
        "title": title,
        "message": message,
        "user_id": ObjectId(user_id),
        "alert_type": alert_type,
        "is_read": False,
        "created_at": datetime.utcnow()
    }
    result = await notifications_collection.insert_one(notification)
    return str(result.inserted_id)

async def get_notifications(user_id: str):
    cursor = notifications_collection.find({"user_id": ObjectId(user_id)})
    notifications = []
    async for n in cursor:
        n["_id"] = str(n["_id"])
        notifications.append(n)
    return notifications
