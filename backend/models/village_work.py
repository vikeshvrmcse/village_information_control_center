from pydantic import BaseModel, Field
from bson import ObjectId
from datetime import datetime
from typing import Optional
from models.user import PyObjectId

class VillageWork(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    title: str
    description: str
    budget: float
    created_by: PyObjectId
    approved_by: Optional[PyObjectId]
    contractor_id: Optional[PyObjectId]
    status: str = "PENDING"
    progress: int = 0
    village_id: PyObjectId
    ward_id: Optional[PyObjectId]
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        allow_population_by_field_name = True
        json_encoders = {ObjectId: str}
