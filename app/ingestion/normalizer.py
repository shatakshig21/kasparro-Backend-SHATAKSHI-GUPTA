from sqlalchemy.orm import Session
from app.core.models import NormalizedRecord, RawAPIData, RawCSVData


def normalize_data(db: Session):
    inserted = 0

    api_records = db.query(RawAPIData).all()
    for r in api_records:
        exists = (
            db.query(NormalizedRecord)
            .filter(
                NormalizedRecord.source == "api",
                NormalizedRecord.record_key == r.external_id,
            )
            .first()
        )

        if exists:
            continue

        norm = NormalizedRecord(
            source="api",
            record_key=r.external_id,
            title=r.payload.get("title"),
            category="api_data",
            value=None,
            raw_ref=str(r.id),
        )
        db.add(norm)
        inserted += 1

    csv_records = db.query(RawCSVData).all()
    for r in csv_records:
        exists = (
            db.query(NormalizedRecord)
            .filter(
                NormalizedRecord.source == "csv",
                NormalizedRecord.record_key == r.row_hash,
            )
            .first()
        )

        if exists:
            continue

        norm = NormalizedRecord(
            source="csv",
            record_key=r.row_hash,
            title=str(r.payload.get("name", "")),
            category="csv_data",
            value=None,
            raw_ref=str(r.id),
        )
        db.add(norm)
        inserted += 1

    db.commit()
    return inserted
