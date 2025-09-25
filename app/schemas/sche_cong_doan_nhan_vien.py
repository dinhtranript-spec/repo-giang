from typing import Optional
from pydantic import BaseModel, Field


class CongDoanNhanVienCreateRequest(BaseModel):
    ma_cong_doan: str = Field(max_length=5)
    ma_nhan_vien: str = Field(max_length=5)
    ma_du_an: str = Field(max_length=5)
    ma_ket_qua: str = Field(max_length=5)
    ngay_bat_dau_du_kien: str = Field(max_length=5)
    ngay_ket_thuc_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau_thuc_te: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_thuc_te: Optional[str] = Field(default=None, max_length=5)


class CongDoanNhanVienUpdateRequest(BaseModel):
    ma_ket_qua: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau_thuc_te: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_thuc_te: Optional[str] = Field(default=None, max_length=5)


class CongDoanNhanVienResponse(BaseModel):
    ma_cong_doan: str
    ma_nhan_vien: str
    ma_du_an: str
    ma_ket_qua: str
    ngay_bat_dau_du_kien: str
    ngay_ket_thuc_du_kien: Optional[str] = None
    ngay_bat_dau_thuc_te: Optional[str] = None
    ngay_ket_thuc_thuc_te: Optional[str] = None


