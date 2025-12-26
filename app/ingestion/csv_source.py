import pandas as pd
import hashlib
from sqlalchemy.orm import Session
from app.core.models import RawCSVData


def ingest_csv_data(db: Session, file_path="data/sample.csv"):
    df = pd.read_csv(file_path)
    inserted = 0

    for _, row in df.iterrows():
        row_hash = hashlib.md5(str(row.to_dict()).encode()).hexdigest()

        exists = (
            db.query(RawCSVData)
            .filter(RawCSVData.row_hash == row_hash)
            .first()
        )

        if exists:
            continue

        record = RawCSVData(
            source="csv",
            row_hash=row_hash,
            payload=row.to_dict(),
        )

        db.add(record)
        inserted += 1

    db.commit()
    return inserted
