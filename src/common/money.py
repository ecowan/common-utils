from datetime import datetime
from pydantic import BaseModel


class Money(BaseModel):
    cents: int
    currency: str = "USD"

    class Config:
        allow_mutation = False


def now_stamp() -> str:
    # deprecated utcnow — shared by every consumer, so fixing it here matters first
    return datetime.utcnow().isoformat()
