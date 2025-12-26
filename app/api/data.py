import time
import uuid
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.models import NormalizedRecord
from app.core.security import verify_api_key
from fastapi import Depends

router = APIRouter()

@router.get("/")
def get_data(
    page: int = Query(1, ge=1),
    limit: int = Query(10, le=100),
    source: str | None = None,
    db: Session = Depends(get_db),
    _: str = Depends(verify_api_key)
):

    start = time.time()

    query = db.query(NormalizedRecord)

    if source:
        query = query.filter(NormalizedRecord.source == source)

    total = query.count()

    records = (
        query
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    latency = round((time.time() - start) * 1000, 2)

    return {
        "request_id": str(uuid.uuid4()),
        "api_latency_ms": latency,
        "pagination": {
            "page": page,
            "limit": limit,
            "total": total
        },
        "data": [
            {
                "id": r.id,
                "source": r.source,
                "title": r.title,
                "category": r.category,
                "value": r.value
            }
            for r in records
        ],
    }
