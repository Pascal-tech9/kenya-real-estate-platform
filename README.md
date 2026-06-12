# Kenya Real Estate Intelligence Platform

A luxury real estate intelligence platform for the Kenyan market. Find properties, analyze investment yields, predict area growth, and detect fraudulent listings.

## Features

- **Property Listings** — Browse properties across Kenya with filters for city, area, price, bedrooms, and property type
- **Area Analytics** — Average prices, growth rates, rental yields, risk scores, and price predictions per area
- **Yield Calculator** — Calculate gross yield, net yield, monthly cashflow, and ROI for any property
- **Price Prediction** — AI-powered 6-12 month price predictions with confidence scores
- **Fraud Detection** — Trust badges, price anomaly detection, and suspicious listing flags
- **Lead Capture** — Register investors, landlords, buyers, and tenants

## Tech Stack

Python · FastAPI · REST API

## Quick Start

```bash
# Run the backend
cd backend
python simple_main.py

# Open in browser
http://localhost:8000

# View API docs
http://localhost:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/listings` | All properties |
| GET | `/api/v1/areas` | All areas with analytics |
| POST | `/api/v1/analytics/yield` | Calculate investment yield |
| POST | `/api/v1/analytics/predict` | Predict future prices |
| POST | `/api/v1/leads` | Register a lead |
| GET | `/api/v1/fraud/check/{id}` | Check fraud score |

## Author

**Pascal Wangai** — wangaipascal@gmail.com