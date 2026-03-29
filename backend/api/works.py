from fastapi import APIRouter, Depends, HTTPException
from typing import List
from models.complaint import Complaint
from database.mongodb import complaints_collection
from core.dependencies import get_current_user, role_required

router = APIRouter(prefix="/complaints", tags=["complaints"])

# Villager submits complaint
@router.post("/", dependencies=[Depends(role_required("VILLAGER"))])
async def create_complaint(complaint: Complaint, current_user: dict = Depends(get_current_user)):
    complaint.user_id = current_user["user_id"]
    result = await complaints_collection.insert_one(complaint.dict(exclude={"id"}))
    return {"complaint_id": str(result.inserted_id)}

# List complaints for a village (Secretary / Pradhan)
@router.get("/", dependencies=[Depends(role_required("SECRETARY", "PRADHAN", "UP_PRADHAN"))])
async def list_complaints(current_user: dict = Depends(get_current_user)):
    complaints = []
    cursor = complaints_collection.find({"village_id": current_user["village_id"]})
    async for c in cursor:
        c["_id"] = str(c["_id"])
        complaints.append(c)
    return complaints
