from pydantic import BaseModel
from typing import List , Dict , Any


class ProductFetchInput(BaseModel):
    product_id: int = None   # Optional


# Output Schema
class ProductFetchResult(BaseModel):
    status: str
    message: str
    products: List[Dict[str, Any]]