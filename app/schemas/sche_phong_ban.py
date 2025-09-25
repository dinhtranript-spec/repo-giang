from typing import Optional
from pydantic import BaseModel, Field


class PhongBanCreateRequest(BaseModel):
    ma_phong_ban: str = Field(max_length=5)
    ten_phong_ban: str = Field(max_length=5)
    ngay_thanh_lap: str = Field(max_length=5)


class PhongBanUpdateRequest(BaseModel):
    ten_phong_ban: Optional[str] = Field(default=None, max_length=5)
    ngay_thanh_lap: Optional[str] = Field(default=None, max_length=5)


class PhongBanResponse(BaseModel):
    ma_phong_ban: str
    ten_phong_ban: str
    ngay_thanh_lap: str


