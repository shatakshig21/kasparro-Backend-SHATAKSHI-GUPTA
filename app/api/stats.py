from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.models import ETLRun, NormalizedRecord
from app.core.security import verify_api_key

router = APIRouter()

@router.get("/")
def get_stats(db: Session = Depends(get_db)):
    total_records = db.query(NormalizedRecord).count()

    last_run = (
        db.query(ETLRun)
        .order_by(ETLRun.started_at.desc())
        .first()
    )

    return {
        "total_records": total_records,
        "last_etl_run": {
            "status": last_run.status if last_run else None,
            "started_at": last_run.started_at if last_run else None,
            "finished_at": last_run.finished_at if last_run else None,
            "records_processed": last_run.records_processed if last_run else 0,
        }
    }
