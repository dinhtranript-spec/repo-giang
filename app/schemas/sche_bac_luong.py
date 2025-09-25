from typing import Optional
from pydantic import BaseModel, Field


class BacLuongBaseRequest(BaseModel):
    luong: str = Field(max_length=5)


class BacLuongCreateRequest(BacLuongBaseRequest):
    ma_bac_luong: str = Field(max_length=5)


class BacLuongUpdateRequest(BaseModel):
    luong: Optional[str] = Field(default=None, max_length=5)


class BacLuongResponse(BaseModel):
    ma_bac_luong: str
    luong: str


