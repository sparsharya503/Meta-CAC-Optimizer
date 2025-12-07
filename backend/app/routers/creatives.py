from fastapi import APIRouter
from app.models.schemas import Creative


router = APIRouter(prefix="/creatives")


@router.post("/")
def upload_creative(data: Creative):
# save to db later; MVP = return mock ID
    return {"creative_id": "mock123", "status": "saved"}