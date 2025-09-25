from typing import Optional
from pydantic import BaseModel, Field


class LuongCreateRequest(BaseModel):
    ma_nhan_vien: str = Field(max_length=5)
    ma_bac_luong: str = Field(max_length=5)
    he_so_luong: str = Field(max_length=5)
    ngay_bat_dau: str = Field(max_length=5)
    ngay_ket_thuc: Optional[str] = Field(default=None, max_length=5)


class LuongUpdateRequest(BaseModel):
    he_so_luong: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc: Optional[str] = Field(default=None, max_length=5)


class LuongResponse(BaseModel):
    ma_nhan_vien: str
    ma_bac_luong: str
    he_so_luong: str
    ngay_bat_dau: str
    ngay_ket_thuc: Optional[str] = None


