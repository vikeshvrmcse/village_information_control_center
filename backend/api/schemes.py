from fastapi import APIRouter, Depends
from models.scheme import Scheme
from database.mongodb import schemes_collection
from core.dependencies import role_required, get_current_user

router = APIRouter(prefix="/schemes", tags=["schemes"])

# Create a scheme (Secretary / Pradhan)
@router.post("/", dependencies=[Depends(role_required("SECRETARY", "PRADHAN"))])
async def create_scheme(scheme: Scheme, current_user: dict = Depends(get_current_user)):
    scheme.created_by = current_user["user_id"]
    scheme.village_id = current_user["village_id"]
    result = await schemes_collection.insert_one(scheme.dict(exclude={"id"}))
    return {"scheme_id": str(result.inserted_id)}

# List schemes for a village
@router.get("/", dependencies=[Depends(role_required("VILLAGER", "SECRETARY", "PRADHAN"))])
async def list_schemes(current_user: dict = Depends(get_current_user)):
    schemes = []
    cursor = schemes_collection.find({"village_id": current_user["village_id"]})
    async for s in cursor:
        s["_id"] = str(s["_id"])
        schemes.append(s)
    return schemes
