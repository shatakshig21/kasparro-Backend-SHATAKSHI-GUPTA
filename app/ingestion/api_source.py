import requests
from sqlalchemy.orm import Session
from app.core.models import RawAPIData
from app.schemas.api_schema import APIRecordSchema

API_URL = "https://jsonplaceholder.typicode.com/posts"


def ingest_api_data(db: Session):
    response = requests.get(API_URL)
    data = response.json()

    inserted = 0

    for item in data:
        validated = APIRecordSchema(**item)

        exists = (
            db.query(RawAPIData)
            .filter(
                RawAPIData.source == "api",
                RawAPIData.external_id == str(validated.id),
            )
            .first()
        )

        if exists:
            continue

        record = RawAPIData(
            source="api",
            external_id=str(validated.id),
            payload=validated.dict(),
        )

        db.add(record)
        inserted += 1

    db.commit()
    return inserted
