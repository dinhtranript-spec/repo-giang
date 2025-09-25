from typing import Optional
from pydantic import BaseModel, Field


class ViTriCreateRequest(BaseModel):
    ma_vi_tri: str = Field(max_length=5)
    ten_vi_tri: str = Field(max_length=5)
    luong: str = Field(max_length=5)


class ViTriUpdateRequest(BaseModel):
    ten_vi_tri: Optional[str] = Field(default=None, max_length=5)
    luong: Optional[str] = Field(default=None, max_length=5)


class ViTriResponse(BaseModel):
    ma_vi_tri: str
    ten_vi_tri: str
    luong: str


