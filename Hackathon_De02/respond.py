from pydantic import BaseModel 
from typing import Generic, TypeVar


T = TypeVar("T")

class StandartRespond(BaseModel, Generic[T]):
    status_code: int
    error: str | None 
    message: str
    data: T
    
