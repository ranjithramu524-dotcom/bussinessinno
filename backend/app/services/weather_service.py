import httpx
from typing import Dict, Any
from app.config import settings

async def get_rural_weather(region: str = "Thanjavur, Tamil Nadu") -> Dict[str, Any]:
    if settings.WEATHER_API_KEY:
        try:
            url = f"https://api.weatherapi.com/v1/current.json?key={settings.WEATHER_API_KEY}&q={region}"
            async with httpx.AsyncClient(timeout=5.0) as client:
                res = await client.get(url)
                if res.status_code == 200:
                    d = res.json()
                    curr = d.get("current", {})
                    return {
                        "region": region,
                        "temperature_c": curr.get("temp_c", 29.5),
                        "humidity_pct": curr.get("humidity", 68),
                        "condition": curr.get("condition", {}).get("text", "Partly Cloudy"),
                        "wind_kph": curr.get("wind_kph", 12.0),
                        "rain_probability_pct": 20,
                        "risk_level": "Low",
                        "advisory": "Ideal conditions for open field drying and produce harvest.",
                        "is_live": True
                    }
        except Exception:
            pass

    # High-quality realistic rural weather simulation
    return {
        "region": region,
        "temperature_c": 30.2,
        "humidity_pct": 71,
        "condition": "Favorable Solar Hours",
        "wind_kph": 11.5,
        "rain_probability_pct": 15,
        "risk_level": "Low",
        "advisory": "Optimal conditions for agricultural transport and local mandi trading. Keep produce sheltered by evening.",
        "is_live": False,
        "provider": "MockWeatherProvider"
    }
