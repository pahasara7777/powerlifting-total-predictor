"""Vercel entrypoint: JSON API + static page. Run locally: uvicorn index:app"""
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

import predictor as P

app = FastAPI()
PAGE = Path(__file__).parent / "public" / "index.html"


class Quick(BaseModel):
    sex: str = Field(pattern="^(Male|Female)$")
    equipment: str
    bodyweight: float = Field(ge=30, le=250)
    age: int | None = Field(default=None, ge=12, le=90)
    federation: str = "USAPL"
    country: str = "USA"
    year: int = Field(default=P.LATEST_YEAR, ge=1974, le=2030)


class Next(BaseModel):
    sex: str = Field(pattern="^(Male|Female)$")
    equipment: str
    age: int = Field(ge=12, le=90)
    bodyweight: float = Field(ge=30, le=250)
    prev_bodyweight: float = Field(ge=30, le=250)
    squat: float = Field(ge=20, le=600)
    bench: float = Field(ge=10, le=500)
    deadlift: float = Field(ge=30, le=520)
    days_since: int = Field(ge=1, le=5000)
    n_prior: int = Field(ge=1, le=100)
    best_ever: float = Field(default=0, ge=0, le=1500)
    avg_total: float = Field(default=0, ge=0, le=1500)
    total_2: float = Field(default=0, ge=0, le=1500)
    total_3: float = Field(default=0, ge=0, le=1500)
    federation: str = "USAPL"
    country: str = "USA"
    year: int = Field(default=P.LATEST_YEAR, ge=1974, le=2030)


@app.get("/", response_class=HTMLResponse)
def home():
    return PAGE.read_text(encoding="utf8")


@app.get("/api/options")
def options():
    nx = P.META["next"]
    return dict(equipment=P.EQUIPMENT, federations=P.FED_SORTED, countries=P.COUNTRY_SORTED,
                year=P.LATEST_YEAR, mae=nx["MAE"], r2=nx["R2"], n=nx["n"], quick_mae=P.META["total"]["MAE"])


@app.post("/api/quick")
def quick(b: Quick):
    return P.predict_total(b.sex, b.equipment, b.bodyweight, b.age, b.federation, b.country, b.year)


@app.post("/api/next")
def nxt(b: Next):
    return P.predict_next(b.sex, b.equipment, b.age, b.bodyweight, b.prev_bodyweight, b.squat, b.bench,
                          b.deadlift, b.days_since, b.n_prior, b.best_ever, b.avg_total, b.total_2,
                          b.total_3, b.federation, b.country, b.year)
