from fastapi import APIRouter, HTTPException
from fastapi.encoders import jsonable_encoder

from plombery.orchestrator import orchestrator
from plombery.api.authentication import NeedsAuth
from plombery.pipeline.pipeline import Pipeline
from plombery.pipeline.trigger import Trigger


router = APIRouter(prefix="/cache", tags=["Cache"], dependencies=[NeedsAuth])


@router.get("/")
def get_cache(key: str):
    return "Hello, World!"
