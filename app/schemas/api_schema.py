from pydantic import BaseModel

class APIRecordSchema(BaseModel):
    userId: int
    id: int
    title: str
    body: str
