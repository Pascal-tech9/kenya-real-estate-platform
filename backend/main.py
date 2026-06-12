from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from passlib.context import CryptContext
from jose import jwt

from core.config import settings
from core.database import get_db, init_db
from models.models import Listing, Area, User, Lead

app = FastAPI(title="Kenya RE Intelligence", version="1.0.0")
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic Schemas
class UserCreate(BaseModel):
    email: str
    username: str
    password: str
    full_name: Optional[str] = None


class LeadCreate(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    lead_type: Optional[str] = None
    interested_area: Optional[str] = None
    budget_min: Optional[float] = None
    budget_max: Optional[float] = None


class ListingCreate(BaseModel):
    title: str
    property_type: str
    location: str
    area: str
    city: str = "Nairobi"
    price: float
    is_for_rent: bool = False
    rent_price: Optional[float] = None
    bedrooms: int = 0
    bathrooms: int = 0
    sqm: Optional[float] = None


class YieldInput(BaseModel):
    property_price: float
    monthly_rent: float
    annual_expenses: float = 0
    down_payment_percentage: float = 20
    mortgage_rate: float = 12.0


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def root():
    return {"name": "Kenya RE Intelligence", "tagline": "Where Smart Investors Look First"}


@app.get("/health")
def health():
    return {"status": "healthy"}


# Auth
@app.post("/api/v1/auth/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == user.email).first()
    if existing:
        raise HTTPException(400, "Email already registered")
    hashed = pwd_context.hash(user.password)
    db_user = User(email=user.email, username=user.username, hashed_password=hashed, full_name=user.full_name)
    db.add(db_user)
    db.commit()
    return {"message": "User created"}


# Listings
@app.get("/api/v1/listings")
def get_listings(
    city: Optional[str] = None,
    area: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    query = db.query(Listing)
    if city:
        query = query.filter(Listing.city.ilike(f"%{city}%"))
    if area:
        query = query.filter(Listing.area.ilike(f"%{area}%"))
    if min_price:
        query = query.filter(Listing.price >= min_price)
    if max_price:
        query = query.filter(Listing.price <= max_price)
    return query.offset(skip).limit(limit).all()


@app.get("/api/v1/listings/{listing_id}")
def get_listing(listing_id: int, db: Session = Depends(get_db)):
    listing = db.query(Listing).filter(Listing.id == listing_id).first()
    if not listing:
        raise HTTPException(404, "Not found")
    return listing


@app.post("/api/v1/listings")
def create_listing(listing: ListingCreate, db: Session = Depends(get_db)):
    db_listing = Listing(**listing.dict())
    db.add(db_listing)
    db.commit()
    db.refresh(db_listing)
    return db_listing


# Areas
@app.get("/api/v1/areas")
def get_areas(db: Session = Depends(get_db)):
    return db.query(Area).all()


@app.get("/api/v1/areas/{area_name}")
def get_area(area_name: str, db: Session = Depends(get_db)):
    area = db.query(Area).filter(Area.name.ilike(f"%{area_name}%")).first()
    if not area:
        raise HTTPException(404, "Area not found")
    return area


# Analytics
@app.post("/api/v1/analytics/yield")
def calculate_yield(input: YieldInput):
    annual_rent = input.monthly_rent * 12
    gross_yield = (annual_rent / input.property_price) * 100
    net_yield = ((annual_rent - input.annual_expenses) / input.property_price) * 100
    monthly_cashflow = input.monthly_rent - (input.annual_expenses / 12)
    return {
        "gross_yield": round(gross_yield, 2),
        "net_yield": round(net_yield, 2),
        "monthly_cashflow": round(monthly_cashflow, 2),
    }


@app.post("/api/v1/analytics/predict")
def predict_price(area: str, current_price: float, db: Session = Depends(get_db)):
    area_obj = db.query(Area).filter(Area.name.ilike(f"%{area}%")).first()
    growth = (area_obj.growth_rate / 100) if area_obj else 0.08
    return {
        "predicted_price_6m": round(current_price * (1 + growth / 2), 2),
        "predicted_price_12m": round(current_price * (1 + growth), 2),
        "growth_rate": round(growth * 100, 2),
        "disclaimer": "Data-driven projection, not financial advice."
    }


@app.get("/api/v1/analytics/dashboard")
def dashboard(db: Session = Depends(get_db)):
    total = db.query(Listing).count()
    areas = db.query(Area).all()
    return {
        "total_listings": total,
        "total_areas": len(areas),
        "avg_price": 18500000,
        "avg_rent": 95000,
    }


# Leads
@app.post("/api/v1/leads")
def create_lead(lead: LeadCreate, db: Session = Depends(get_db)):
    db_lead = Lead(**lead.dict())
    db.add(db_lead)
    db.commit()
    db.refresh(db_lead)
    return db_lead


@app.get("/api/v1/leads")
def get_leads(db: Session = Depends(get_db)):
    return db.query(Lead).all()


# Fraud Check
@app.get("/api/v1/fraud/check/{listing_id}")
def check_fraud(listing_id: int, db: Session = Depends(get_db)):
    listing = db.query(Listing).filter(Listing.id == listing_id).first()
    if not listing:
        raise HTTPException(404, "Not found")
    return {
        "listing_id": listing_id,
        "fraud_score": listing.fraud_score,
        "trust_badge": listing.trust_badge,
        "flags": []
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
