from datetime import UTC, datetime

from pydantic import BaseModel, ConfigDict


class Money(BaseModel):
    model_config = ConfigDict(frozen=True)

    cents: int
    currency: str = "USD"


def now_stamp() -> str:
    return datetime.now(UTC).isoformat()
