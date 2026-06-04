import os
import httpx
from fastapi import FastAPI, UploadFile, File, Form, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from typing import Optional

from dotenv import load_dotenv
load_dotenv()

app = FastAPI(title="Farm Intel")

API_BASE = "https://api.weather-ai.co"
API_KEY = os.environ.get("WEATHERAI_API_KEY", "")


def headers():
    return {"Authorization": f"Bearer {API_KEY}"}


@app.get("/api/weather")
async def get_weather(lat: float, lon: float, days: int = 7, units: str = "metric"):
    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.get(
            f"{API_BASE}/v1/weather",
            params={"lat": lat, "lon": lon, "days": days, "units": units, "ai": "true"},
            headers=headers(),
        )
    if r.status_code != 200:
        raise HTTPException(status_code=r.status_code, detail=r.text)
    return r.json()


@app.post("/api/trees/analyze")
async def analyze_trees(
    image: UploadFile = File(...),
    farmerId: Optional[str] = Form(None),
    county: Optional[str] = Form(None),
    landAcres: Optional[str] = Form(None),
    location: Optional[str] = Form(None),
    notes: Optional[str] = Form(None),
):
    image_bytes = await image.read()
    async with httpx.AsyncClient(timeout=60) as client:
        files = {"image": (image.filename, image_bytes, image.content_type)}
        data = {}
        if farmerId:
            data["farmerId"] = farmerId
        if county:
            data["county"] = county
        if landAcres:
            data["landAcres"] = landAcres
        if location:
            data["location"] = location
        if notes:
            data["notes"] = notes

        r = await client.post(
            f"{API_BASE}/v1/trees/analyze",
            files=files,
            data=data,
            headers=headers(),
        )
    if r.status_code != 200:
        raise HTTPException(status_code=r.status_code, detail=r.text)
    return r.json()


@app.get("/api/usage")
async def get_usage():
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(f"{API_BASE}/v1/usage", headers=headers())
    if r.status_code != 200:
        raise HTTPException(status_code=r.status_code, detail=r.text)
    return r.json()


app.mount("/", StaticFiles(directory="static", html=True), name="static")