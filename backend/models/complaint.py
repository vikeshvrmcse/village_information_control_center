from pydantic import BaseModel, Field
from typing import Optional
from bson import ObjectId
from datetime import datetime
from models.user import PyObjectId

class Complaint(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    title: str
    description: str
    category: str                # ROAD, WATER, ELECTRICITY, GARBAGE
    user_id: PyObjectId
    ward_id: Optional[PyObjectId]
    village_id: PyObjectId
    status: str = "PENDING"
    priority: str = "MEDIUM"
    assigned_to: Optional[PyObjectId]
    approved_by: Optional[PyObjectId]
    image_url: Optional[str]
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    resolved_at: Optional[datetime]
    
    class Config:
        allow_population_by_field_name = True
        json_encoders = {ObjectId: str}
