from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.data import router as data_router
from app.api.stats import router as stats_router

app = FastAPI(title="Kasparro ETL Backend")

app.include_router(health_router, prefix="/health")
app.include_router(data_router, prefix="/data")
app.include_router(stats_router, prefix="/stats")

@app.get("/")
def root():
    return {"message": "Kasparro Backend is running"}
