from app.core.db import SessionLocal
from app.ingestion.api_source import ingest_api_data
from app.ingestion.csv_source import ingest_csv_data
from app.ingestion.normalizer import normalize_data
from app.core.models import ETLRun
from datetime import datetime


def run_etl():
    db = SessionLocal()
    run = ETLRun(status="running")
    db.add(run)
    db.commit()

    try:
        api_count = ingest_api_data(db)
        csv_count = ingest_csv_data(db)
        norm_count = normalize_data(db)

        run.status = "success"
        run.records_processed = api_count + csv_count
        run.finished_at = datetime.utcnow()
        db.commit()

    except Exception as e:
        run.status = "failure"
        run.error_message = str(e)
        db.commit()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    run_etl()
