from typing import Optional
from pydantic import BaseModel, Field


class PhongBanNhanVienCreateRequest(BaseModel):
    ma_phong_ban: str = Field(max_length=5)
    ma_nhan_vien: str = Field(max_length=5)
    ma_vi_tri: str = Field(max_length=5)
    ngay_bat_dau: str = Field(max_length=5)
    ngay_ket_thuc: Optional[str] = Field(default=None, max_length=5)


class PhongBanNhanVienUpdateRequest(BaseModel):
    ma_phong_ban: Optional[str] = Field(default=None, max_length=5)
    ma_nhan_vien: Optional[str] = Field(default=None, max_length=5)
    ma_vi_tri: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc: Optional[str] = Field(default=None, max_length=5)


class PhongBanNhanVienResponse(BaseModel):
    ma_phong_ban: str
    ma_nhan_vien: str
    ma_vi_tri: str
    ngay_bat_dau: str
    ngay_ket_thuc: Optional[str] = None


