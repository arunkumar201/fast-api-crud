"""
Simple FastAPI application that implements a basic CRUD API for campaigns.
"""

from datetime import datetime
from typing import Any
from fastapi import Body, FastAPI, HTTPException

GLOBAL_API_PREFIX = "/api/v1"

app = FastAPI(root_path=GLOBAL_API_PREFIX)


app_campaigns = [
    {
        "id": 1,
        "name": "Campaign 1",
        "description": "Campaign 1 description",
        "start_date": "2025-01-01",
        "end_date": "2025-01-01",
        "is_active": True,
        "created_at": "2025-01-01",
        "updated_at": "2025-01-01",
    },
    {
        "id": 2,
        "name": "Campaign 2",
        "description": "Campaign 2 description",
        "start_date": "2025-01-01",
        "end_date": "2025-01-01",
        "is_active": True,
        "created_at": "2025-01-01",
        "updated_at": "2025-01-01",
    },
    {
        "id": 3,
        "name": "Campaign 3",
        "description": "Campaign 3 description",
        "start_date": "2025-01-01",
        "end_date": "2025-01-01",
        "is_active": True,
        "created_at": "2025-01-01",
        "updated_at": "2025-01-01",
    },
]


def is_valid_campaign_id(campaign_id: int):
    """ "
    Check if the campaign id is valid
    """
    return campaign_id > 0 and campaign_id <= len(app_campaigns)


@app.get("/")
async def root():
    """
    Root endpoint
    """
    return {"message": "Hello, World!"}


# Campaigns API fields:
# - id
# - name
# - description
# - start_date
# - end_date
# - is_active
# - created_at
# - updated_at
@app.get("/campaigns")
async def get_campaigns():
    """
    Get all campaigns
    """
    return {"data": app_campaigns, "message": "Campaigns fetched successfully"}


@app.get("/campaigns/{campaign_id}")
async def get_campaign(campaign_id: int):
    """
    Get a campaign by id
    """
    if not is_valid_campaign_id(campaign_id):
        raise HTTPException(status_code=404, detail="Campaign not found")

    campaign_to_get = None
    for campaign in app_campaigns:
        if campaign["id"] == campaign_id:
            campaign_to_get = campaign
            break
    if not campaign_to_get:
        raise HTTPException(status_code=404, detail="Campaign not found")

    return {"data": campaign_to_get, "message": "Campaign fetched successfully"}


@app.delete("/campaigns/{campaign_id}")
async def delete_campaign(campaign_id: int):
    """
    Delete a campaign by id
    """
    if not is_valid_campaign_id(campaign_id):
        raise HTTPException(status_code=404, detail="Campaign not found")
    campaign_to_delete = None
    for campaign in app_campaigns:
        if campaign["id"] == campaign_id:
            campaign_to_delete = campaign
            break
    if campaign_to_delete:
        app_campaigns.remove(campaign_to_delete)
        return {"data": campaign_to_delete, "message": "Campaign deleted successfully"}
    raise HTTPException(status_code=404, detail="Campaign not found")


@app.post("/campaigns")
async def create_campaign(
    body: dict[str, Any] = Body(
        ...,
        example={
            "name": "Campaign sample",
            "description": "This is a sample campaign",
            "start_date": "2025-01-01",
            "end_date": "2025-01-02",
        },
    )
):
    """
    Create a new campaign
    """
    campaign = body
    campaign["id"] = len(app_campaigns) + 1
    campaign["created_at"] = datetime.now().isoformat()
    campaign["updated_at"] = datetime.now().isoformat()
    campaign["is_active"] = True
    app_campaigns.append(campaign)
    return {"message": "Campaign created successfully", "data": campaign}


@app.put("/campaigns/{campaign_id}")
async def update_campaign(
    campaign_id: int,
    body: dict[str, Any] = Body(
        ...,
        example={
            "name": "Campaign sample",
            "description": "This is a sample campaign",
            "start_date": "2025-01-01",
            "end_date": "2025-01-02",
        },
    ),
):
    """
    Update a campaign by id
    """
    if not is_valid_campaign_id(campaign_id):
        raise HTTPException(status_code=404, detail="Campaign not found")
    campaign_to_update = None
    for campaign in app_campaigns:
        if campaign["id"] == campaign_id:
            campaign_to_update = campaign
            break
    if not campaign_to_update:
        raise HTTPException(status_code=404, detail="Campaign not found")
    new_campaign: Any = {
        "id": campaign_to_update["id"],
        "name": body["name"] if "name" in body else "",
        "description": body["description"] if "description" in body else "",
        "start_date": body["start_date"] if "start_date" in body else "",
        "end_date": body["end_date"] if "end_date" in body else "",
        "is_active": body["is_active"] if "is_active" in body else True,
        "created_at": campaign_to_update["created_at"],
        "updated_at": datetime.now().isoformat(),
    }
    campaign_to_update.update(new_campaign)
    return {"message": "Campaign updated successfully", "data": campaign_to_update}


@app.patch("/campaigns/{campaign_id}")
async def update_campaign_status(
    campaign_id: int, body: dict[str, Any] = Body(..., example={"is_active": True})
):
    """
    Update a campaign status by id
    """
    if not is_valid_campaign_id(campaign_id):
        raise HTTPException(status_code=404, detail="Campaign not found")
    campaign_to_update = None
    for campaign in app_campaigns:
        if campaign["id"] == campaign_id:
            campaign_to_update = campaign
            break
    if not campaign_to_update:
        raise HTTPException(status_code=404, detail="Campaign not found")
    new_campaign: Any = {
        "id": campaign_to_update["id"],
        "is_active": body["is_active"] if "is_active" in body else campaign_to_update["is_active"],
        "updated_at": datetime.now().isoformat(),
        "description": (
            body["description"]
            if "description" in body
            else campaign_to_update["description"]
        ),
        "start_date": (
            body["start_date"]
            if "start_date" in body
            else campaign_to_update["start_date"]
        ),
        "end_date": (
            body["end_date"]
            if "end_date" in body
            else campaign_to_update["end_date"]
        ),
    }
    campaign_to_update.update(new_campaign)
    return {"message": "Campaign updated successfully", "data": campaign_to_update}
