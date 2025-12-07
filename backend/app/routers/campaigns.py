from fastapi import APIRouter
from app.models.schemas import CampaignCreate
from app.services.meta_api import MetaAPI


router = APIRouter(prefix="/campaigns")
meta = MetaAPI()


@router.post("/")
def create_campaign(c: CampaignCreate):
    campaign = meta.create_campaign(c)
    return campaign


@router.post("/{campaign_id}/adjust")
def adjust_budget(campaign_id: str, metrics: dict):
    # rule-based
    current = metrics.get("current_budget")
    target_cpa = metrics.get("target_cpa")
    cpa = metrics.get("cpa")

    new_budget = current * (1.2 if cpa < target_cpa else 0.8)
    return meta.update_budget(campaign_id, int(new_budget))