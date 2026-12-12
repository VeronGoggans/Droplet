from pydantic import BaseModel
from typing import Optional, Any, Union
from uuid import UUID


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


class SetRequest(BaseModel):
    key: str
    value: Any
    ttl: Optional[int] = 0
    namespace: Optional[str] = ''


class SetBatchRequest(BaseModel):
    pairs: dict[str, Any]
    ttl: Optional[int] = 0
    namespace: Optional[str] = ''


class DeleteRequest(BaseModel):
    key: str
    namespace: Optional[str] = ''


class DeleteBatchRequest(BaseModel):
    keys: list[str]
    namespace: Optional[str] = ''


class EqualToRequest(BaseModel):
    value: Union[str, int, float, bool, UUID, bytes]


class CompareAndSetRequest(BaseModel):
    key: str
    expected: Any
    new_value: Any
    ttl: Optional[int] = 0
    namespace: Optional[str] = ''


class TTLRequest(BaseModel):
    key: str
    namespace: Optional[str] = ''


class CounterRequest(BaseModel):
    key: str
    amount: Optional[int] = 1
    namespace: Optional[str] = ''
