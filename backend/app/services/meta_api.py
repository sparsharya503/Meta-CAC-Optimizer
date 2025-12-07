import requests
from app.config import settings


BASE = f"https://graph.facebook.com/{settings.API_VERSION}"


class MetaAPI:
    def create_creative(self, creative: dict):
        url = f"{BASE}/act_{settings.META_AD_ACCOUNT_ID}/adcreatives"
        payload = {
        "name": creative["name"],
        "object_story_spec": {
        "link_data": {
        "message": creative["description"],
        "link": "https://brand.com",
        "image_hash": creative["image_hash"]
        },
        "page_id": creative["page_id"]
        },
        "access_token": settings.META_ACCESS_TOKEN
        }
        return requests.post(url, json=payload).json()


    def create_campaign(self, data):
        url = f"{BASE}/act_{settings.META_AD_ACCOUNT_ID}/campaigns"
        payload = {
        "name": "CAC Optimized Campaign",
        "objective": "SALES",
        "status": "PAUSED",
        "access_token": settings.META_ACCESS_TOKEN
        }
        return requests.post(url, data=payload).json()


    def update_budget(self, campaign_id, budget):
        url = f"{BASE}/{campaign_id}"
        payload = {
        "daily_budget": budget,
        "access_token": settings.META_ACCESS_TOKEN
        }
        return requests.post(url, data=payload).json()