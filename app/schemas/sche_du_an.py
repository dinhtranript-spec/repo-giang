from typing import Optional
from pydantic import BaseModel, Field


class DuAnCreateRequest(BaseModel):
    ma_du_an: str = Field(max_length=5)
    ten_du_an: Optional[str] = Field(default=None, max_length=5)
    ma_loai_du_an: str = Field(max_length=5)
    ma_nhan_vien: str = Field(max_length=5)
    ma_phong_ban: str = Field(max_length=5)
    ngay_bat_dau_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau_thuc_te: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_thuc_te: Optional[str] = Field(default=None, max_length=5)


class DuAnUpdateRequest(BaseModel):
    ten_du_an: Optional[str] = Field(default=None, max_length=5)
    ma_loai_du_an: Optional[str] = Field(default=None, max_length=5)
    ma_nhan_vien: Optional[str] = Field(default=None, max_length=5)
    ma_phong_ban: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau_thuc_te: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_thuc_te: Optional[str] = Field(default=None, max_length=5)


class DuAnResponse(BaseModel):
    ma_du_an: str
    ten_du_an: Optional[str] = None
    ma_loai_du_an: str
    ma_nhan_vien: str
    ma_phong_ban: str
    ngay_bat_dau_du_kien: Optional[str] = None
    ngay_ket_thuc_du_kien: Optional[str] = None
    ngay_bat_dau_thuc_te: Optional[str] = None
    ngay_ket_thuc_thuc_te: Optional[str] = None


