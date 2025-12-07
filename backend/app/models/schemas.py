from pydantic import BaseModel
from typing import Optional

class Creative(BaseModel):
    """
    Schema for Creative entity
    """
    name:str
    description:str
    image_url:str

class CampaignCreate(BaseModel):
    """
    Schema for Campaign entity
    """
    object:str = "SALES"
    budget:int
    audience:dict
    creative_id:Optional[int] = None

