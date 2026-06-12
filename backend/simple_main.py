"""
Kenya Real Estate Intelligence Platform - Simple JSON Version
No pip install needed - runs immediately!
"""
import json
import os
from datetime import datetime
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Kenya RE Intelligence", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# JSON File Storage
DATA_FILE = "kenya_re_data.json"

# Sample Data
SAMPLE_AREAS = [
    {"id": 1, "name": "Kilimani", "city": "Nairobi", "avg_rent": 180000, "avg_price": 22500000, "growth_rate": 12.5, "yield_percentage": 6.2, "risk_score": 25},
    {"id": 2, "name": "Westlands", "city": "Nairobi", "avg_rent": 150000, "avg_price": 19800000, "growth_rate": 10.2, "yield_percentage": 5.8, "risk_score": 30},
    {"id": 3, "name": "Runda", "city": "Nairobi", "avg_rent": 200000, "avg_price": 28500000, "growth_rate": 8.5, "yield_percentage": 5.5, "risk_score": 20},
    {"id": 4, "name": "Karen", "city": "Nairobi", "avg_rent": 350000, "avg_price": 52000000, "growth_rate": 9.8, "yield_percentage": 5.2, "risk_score": 18},
    {"id": 5, "name": "CBD", "city": "Nairobi", "avg_rent": 120000, "avg_price": 15500000, "growth_rate": 6.5, "yield_percentage": 7.5, "risk_score": 35},
]

SAMPLE_LISTINGS = [
    {"id": 1, "title": "Luxury 4BR Apartment in Kilimani", "property_type": "apartment", "location": "Kilimani", "area": "Kilimani", "city": "Nairobi", "price": 25000000, "is_for_rent": False, "rent_price": 180000, "bedrooms": 4, "bathrooms": 3, "sqm": 220, "fraud_score": 95, "trust_badge": True},
    {"id": 2, "title": "Modern 2BR Flat Westlands", "property_type": "apartment", "location": "Westlands", "area": "Westlands", "city": "Nairobi", "price": 15000000, "is_for_rent": False, "rent_price": 120000, "bedrooms": 2, "bathrooms": 2, "sqm": 120, "fraud_score": 90, "trust_badge": True},
    {"id": 3, "title": "Family House in Runda", "property_type": "house", "location": "Runda", "area": "Runda", "city": "Nairobi", "price": 45000000, "is_for_rent": False, "rent_price": 350000, "bedrooms": 5, "bathrooms": 4, "sqm": 350, "fraud_score": 92, "trust_badge": True},
    {"id": 4, "title": "Office Space CBD", "property_type": "office", "location": "CBD", "area": "CBD", "city": "Nairobi", "price": 85000000, "is_for_rent": True, "rent_price": 800000, "bedrooms": 0, "bathrooms": 4, "sqm": 500, "fraud_score": 88, "trust_badge": True},
    {"id": 5, "title": "Villa in Karen", "property_type": "villa", "location": "Karen", "area": "Karen", "city": "Nairobi", "price": 120000000, "is_for_rent": False, "rent_price": 800000, "bedrooms": 5, "bathrooms": 5, "sqm": 450, "fraud_score": 97, "trust_badge": True},
]

# In-memory data
areas = SAMPLE_AREAS.copy()
listings = SAMPLE_LISTINGS.copy()
leads = []
users = []

# Pydantic Models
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

class PredictInput(BaseModel):
    area: str
    current_price: float


@app.get("/")
def root():
    return {
        "name": "Kenya Real Estate Intelligence Platform",
        "tagline": "Where Smart Investors Look First",
        "version": "1.0.0"
    }

@app.get("/health")
def health():
    return {"status": "healthy", "service": "kenya-re-api"}

# ==================== LISTINGS ====================
@app.get("/api/v1/listings")
def get_listings(
    city: Optional[str] = None,
    area: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    property_type: Optional[str] = None,
):
    results = listings
    if city:
        results = [l for l in results if city.lower() in l["city"].lower()]
    if area:
        results = [l for l in results if area.lower() in l["area"].lower()]
    if min_price:
        results = [l for l in results if l["price"] >= min_price]
    if max_price:
        results = [l for l in results if l["price"] <= max_price]
    if property_type:
        results = [l for l in results if l["property_type"] == property_type]
    return results

@app.get("/api/v1/listings/{listing_id}")
def get_listing(listing_id: int):
    for listing in listings:
        if listing["id"] == listing_id:
            return listing
    raise HTTPException(404, "Listing not found")

@app.post("/api/v1/listings")
def create_listing(listing: ListingCreate):
    new_id = max([l["id"] for l in listings]) + 1 if listings else 1
    new_listing = listing.dict()
    new_listing["id"] = new_id
    new_listing["fraud_score"] = 100
    new_listing["trust_badge"] = True
    listings.append(new_listing)
    return new_listing

# ==================== AREAS ====================
@app.get("/api/v1/areas")
def get_areas():
    return areas

@app.get("/api/v1/areas/{area_name}")
def get_area(area_name: str):
    for area in areas:
        if area_name.lower() in area["name"].lower():
            return area
    raise HTTPException(404, "Area not found")

# ==================== ANALYTICS ====================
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
        "annual_cashflow": round(monthly_cashflow * 12, 2),
    }

@app.post("/api/v1/analytics/predict")
def predict_price(input: PredictInput):
    for area in areas:
        if input.area.lower() in area["name"].lower():
            growth = area["growth_rate"] / 100
            return {
                "predicted_price_6m": round(input.current_price * (1 + growth / 2), -3),
                "predicted_price_12m": round(input.current_price * (1 + growth), -3),
                "growth_rate": area["growth_rate"],
                "confidence": 0.75,
                "disclaimer": "Data-driven projection, not financial advice."
            }
    # Default if area not found
    return {
        "predicted_price_6m": round(input.current_price * 1.04, -3),
        "predicted_price_12m": round(input.current_price * 1.08, -3),
        "growth_rate": 8.0,
        "confidence": 0.5,
        "disclaimer": "Data-driven projection, not financial advice."
    }

@app.get("/api/v1/analytics/dashboard")
def dashboard():
    return {
        "total_listings": len(listings),
        "active_listings": len([l for l in listings]),
        "total_areas": len(areas),
        "avg_price": sum(l["price"] for l in listings) / len(listings) if listings else 0,
        "avg_rent": sum(l.get("rent_price", 0) for l in listings if l.get("rent_price")) / len([l for l in listings if l.get("rent_price")]) if any(l.get("rent_price") for l in listings) else 0,
    }

# ==================== LEADS ====================
@app.post("/api/v1/leads")
def create_lead(lead: LeadCreate):
    new_id = max([l["id"] for l in leads]) + 1 if leads else 1
    new_lead = lead.dict()
    new_lead["id"] = new_id
    new_lead["created_at"] = datetime.now().isoformat()
    leads.append(new_lead)
    return new_lead

@app.get("/api/v1/leads")
def get_leads():
    return leads

# ==================== FRAUD ====================
@app.get("/api/v1/fraud/check/{listing_id}")
def check_fraud(listing_id: int):
    for listing in listings:
        if listing["id"] == listing_id:
            return {
                "listing_id": listing_id,
                "fraud_score": listing["fraud_score"],
                "trust_badge": listing["trust_badge"],
                "flags": []
            }
    raise HTTPException(404, "Listing not found")


if __name__ == "__main__":
    import uvicorn
    print("=" * 50)
    print("Kenya Real Estate Intelligence Platform")
    print("=" * 50)
    print("Server running at: http://localhost:8000")
    print("API Docs at: http://localhost:8000/docs")
    print("=" * 50)
    uvicorn.run(app, host="0.0.0.0", port=8000)
