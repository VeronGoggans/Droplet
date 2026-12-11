from pydantic import BaseModel
from typing import Optional


class RateLimitRequest(BaseModel):
    key: str
    limit: int
    window: int
    namespace: Optional[str] = ''


class ExistsRequest(BaseModel):
    key: str
    namespace: Optional[str] = ''


class GetRequest(BaseModel):
    key: str
    namespace: Optional[str] = ''


class GetBatchRequest(BaseModel):
    keys: list[str]
    namespace: Optional[str] = ''
