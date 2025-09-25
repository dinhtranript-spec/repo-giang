from typing import Optional
from pydantic import BaseModel, Field


class CongViecCreateRequest(BaseModel):
    ma_cong_viec: str = Field(max_length=5)
    ngay_bat_dau_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau_thuc_te: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_thuc_te: Optional[str] = Field(default=None, max_length=5)


class CongViecUpdateRequest(BaseModel):
    ngay_bat_dau_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau_thuc_te: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_thuc_te: Optional[str] = Field(default=None, max_length=5)


class CongViecResponse(BaseModel):
    ma_cong_viec: str
    ngay_bat_dau_du_kien: Optional[str] = None
    ngay_ket_thuc_du_kien: Optional[str] = None
    ngay_bat_dau_thuc_te: Optional[str] = None
    ngay_ket_thuc_thuc_te: Optional[str] = None


