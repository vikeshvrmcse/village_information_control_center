from pydantic import BaseModel, Field
from typing import List, Optional
from bson import ObjectId
from datetime import datetime
from models.user import PyObjectId

class FamilyMember(BaseModel):
    name: str
    relation: str
    age: int

class VillagerProfile(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    user_id: PyObjectId
    father_name: str
    gender: str
    age: int
    aadhar_number: str
    house_number: str
    land_owned: List[PyObjectId] = []
    family_members: List[FamilyMember] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        allow_population_by_field_name = True
        json_encoders = {ObjectId: str}
