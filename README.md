# Ai-Implementation-and-impact-on-software-engineering

# California House Price Predictor

A machine learning web service that predicts the median house value of a California district, served with **FastAPI** and packaged in **Docker**.

**Live app:** https://house-price-app-v1-43hy.onrender.com
**Docker image:** [sebastian456/house-price-app](https://hub.docker.com/r/sebastian456/house-price-app)

> The live app runs on Render's free tier, so the first request after a period of inactivity can take about 50 seconds while it wakes up.

## About

The model is trained on the **California Housing dataset** (1990 U.S. Census, 20,640 districts, 8 numeric features such as median income, house age, average rooms and location). It predicts the median house value in US dollars.

- **v1:** `RandomForestRegressor`
- **v2 (current):** `GradientBoostingRegressor`

For the default Berkeley, CA example, v1 predicts **$426,158** and v2 predicts **$428,725**. The actual value is $452,600.

## Project structure

```
house-price-app/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI app: loads the model, defines the endpoints
│   ├── schemas.py       # Pydantic input validation and response model
│   └── static/
│       └── index.html   # Simple web form
├── train.py             # Trains the model and saves model/model.joblib
├── requirements.txt
├── Dockerfile           # Trains the model at build time, runs as a non-root user
├── docker-compose.yml   # Local run with security hardening
└── .dockerignore
```

## API endpoints

| Method | Path       | Description                                    |
|--------|------------|------------------------------------------------|
| GET    | `/`        | Web form for entering features                 |
| GET    | `/health`  | Health check: `{"status":"ok","model_loaded":true}` |
| POST   | `/predict` | Returns the predicted price as JSON            |
| GET    | `/docs`    | Interactive Swagger UI                         |

Example request:

```bash
curl -X POST https://house-price-app-v1-43hy.onrender.com/predict \
  -H "Content-Type: application/json" \
  -d '{"med_inc": 8.3252, "house_age": 41, "ave_rooms": 6.984127, "ave_bedrms": 1.02381,
       "population": 322, "ave_occup": 2.555556, "latitude": 37.88, "longitude": -122.23}'
```

Invalid input (for example `"house_age": -5`) is rejected with **HTTP 422** by the rules in `app/schemas.py`.

## Run it yourself

With Docker Compose:

```bash
docker compose up -d --build
```

Or from the published image:

```bash
docker run -p 8000:8000 sebastian456/house-price-app:v2
```

Then open http://localhost:8000.

## Security

- The container runs as a non-root user (`appuser`).
- Docker Compose runs it with a read-only filesystem, all Linux capabilities dropped and `no-new-privileges`.
- A `HEALTHCHECK` monitors the `/health` endpoint.

## Tech stack

Python 3.11 · scikit-learn · FastAPI · Pydantic · Uvicorn · Docker · GitHub Codespaces · Docker Hub · Render
