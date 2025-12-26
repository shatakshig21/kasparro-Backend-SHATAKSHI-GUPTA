from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, JSON, Text, UniqueConstraint
from sqlalchemy.sql import func
from app.core.db import Base

class RawAPIData(Base):
    __tablename__ = "raw_api_data"
    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, default="api_source")
    external_id = Column(String, index=True, nullable=True)
    payload = Column(JSON, nullable=False)
    fetched_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (UniqueConstraint("source", "external_id", name="uq_raw_api_source_external"),)

class RawCSVData(Base):
    __tablename__ = "raw_csv_data"
    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, default="csv_source")
    row_hash = Column(String, index=True, nullable=False)
    payload = Column(JSON, nullable=False)
    fetched_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (UniqueConstraint("source", "row_hash", name="uq_raw_csv_source_rowhash"),)

class NormalizedRecord(Base):
    __tablename__ = "normalized_records"
    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, nullable=False)  # api_source / csv_source / third_source
    record_key = Column(String, nullable=False)  # stable unique key per record
    title = Column(String, nullable=True)
    category = Column(String, nullable=True)
    value = Column(Float, nullable=True)
    occurred_at = Column(DateTime(timezone=True), nullable=True)
    raw_ref = Column(String, nullable=True)  # reference to raw record
    cleaned = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (UniqueConstraint("source", "record_key", name="uq_norm_source_recordkey"),)

class Checkpoint(Base):
    __tablename__ = "checkpoints"
    id = Column(Integer, primary_key=True)
    source = Column(String, unique=True, nullable=False)
    cursor = Column(String, nullable=True)   # e.g., last id, last timestamp, last hash
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

class ETLRun(Base):
    __tablename__ = "etl_runs"
    id = Column(Integer, primary_key=True)
    status = Column(String, nullable=False)  # running/success/failure
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    finished_at = Column(DateTime(timezone=True), nullable=True)
    duration_ms = Column(Integer, nullable=True)
    records_processed = Column(Integer, default=0)
    error_message = Column(Text, nullable=True)
    meta = Column(JSON, nullable=True)
