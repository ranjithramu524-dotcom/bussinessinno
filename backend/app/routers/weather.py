from fastapi import APIRouter
from app.services.weather_service import get_rural_weather

router = APIRouter(prefix="/weather", tags=["Weather"])

@router.get("")
async def get_weather(region: str = "Thanjavur, Tamil Nadu"):
    return await get_rural_weather(region)
