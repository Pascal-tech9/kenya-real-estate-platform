# Quick Setup - Kenya Real Estate Platform

## Step 1: Install Backend Dependencies
```bash
cd C:\Users\Windows\kenya_real_estate\backend
pip install fastapi uvicorn sqlalchemy pydantic python-jose passlib bcrypt python-multipart
```

## Step 2: Run Backend
```bash
python main.py
```

## Step 3: Test API
Open browser: http://localhost:8000

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Root |
| GET | /health | Health check |
| GET | /api/v1/listings | List properties |
| GET | /api/v1/areas | List areas |
| POST | /api/v1/leads | Create lead |
| POST | /api/v1/analytics/yield | Calculate yield |
| POST | /api/v1/analytics/predict | Predict price |

## Example API Calls

```bash
# Get all listings
curl http://localhost:8000/api/v1/listings

# Get areas
curl http://localhost:8000/api/v1/areas

# Calculate yield
curl -X POST http://localhost:8000/api/v1/analytics/yield \
  -H "Content-Type: application/json" \
  -d '{"property_price": 25000000, "monthly_rent": 180000}'
```
