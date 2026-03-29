from pydantic import BaseModel, Field
from bson import ObjectId
from datetime import datetime
from models.user import PyObjectId

class Notification(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    title: str
    message: str
    user_id: PyObjectId
    alert_type: str                # HEALTH, JOB, SCHEME, EMERGENCY
    is_read: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        allow_population_by_field_name = True
        json_encoders = {ObjectId: str}
