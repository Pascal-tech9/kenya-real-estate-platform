from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from core.database import Base
import enum


class PropertyType(str, enum.Enum):
    APARTMENT = "apartment"
    HOUSE = "house"
    VILLA = "villa"
    OFFICE = "office"
    COMMERCIAL = "commercial"
    LAND = "land"


class Listing(Base):
    __tablename__ = "listings"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    property_type = Column(String(50), nullable=False)
    location = Column(String(255), nullable=False)
    area = Column(String(100), nullable=False)
    city = Column(String(100), default="Nairobi")
    price = Column(Float, nullable=False)
    is_for_rent = Column(Boolean, default=False)
    rent_price = Column(Float)
    bedrooms = Column(Integer, default=0)
    bathrooms = Column(Integer, default=0)
    sqm = Column(Float)
    agent_name = Column(String(100))
    agent_phone = Column(String(20))
    source_website = Column(String(100))
    fraud_score = Column(Float, default=100.0)
    trust_badge = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Area(Base):
    __tablename__ = "areas"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    city = Column(String(100), default="Nairobi")
    avg_rent = Column(Float)
    avg_price = Column(Float)
    price_per_sqm_avg = Column(Float)
    growth_rate = Column(Float, default=0.0)
    yield_percentage = Column(Float, default=0.0)
    risk_score = Column(Float, default=50.0)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100))
    role = Column(String(20), default="user")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False)
    phone = Column(String(20))
    lead_type = Column(String(50))
    interested_area = Column(String(100))
    budget_min = Column(Float)
    budget_max = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
