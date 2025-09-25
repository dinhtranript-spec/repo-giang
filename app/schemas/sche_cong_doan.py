from typing import Optional
from pydantic import BaseModel, Field


class CongDoanCreateRequest(BaseModel):
    ma_cong_doan: str = Field(max_length=5)
    ma_cong_doan_truoc_do: str = Field(max_length=5)
    ma_du_an: str = Field(max_length=5)
    ma_nhan_vien: str = Field(max_length=5)
    ngay_bat_dau_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau_thuc_te: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_thuc_te: Optional[str] = Field(default=None, max_length=5)
    ma_ket_qua: str = Field(max_length=5)


class CongDoanUpdateRequest(BaseModel):
    ma_cong_doan_truoc_do: Optional[str] = Field(default=None, max_length=5)
    ma_du_an: Optional[str] = Field(default=None, max_length=5)
    ma_nhan_vien: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_du_kien: Optional[str] = Field(default=None, max_length=5)
    ngay_bat_dau_thuc_te: Optional[str] = Field(default=None, max_length=5)
    ngay_ket_thuc_thuc_te: Optional[str] = Field(default=None, max_length=5)
    ma_ket_qua: Optional[str] = Field(default=None, max_length=5)


class CongDoanResponse(BaseModel):
    ma_cong_doan: str
    ma_cong_doan_truoc_do: str
    ma_du_an: str
    ma_nhan_vien: str
    ngay_bat_dau_du_kien: Optional[str] = None
    ngay_ket_thuc_du_kien: Optional[str] = None
    ngay_bat_dau_thuc_te: Optional[str] = None
    ngay_ket_thuc_thuc_te: Optional[str] = None
    ma_ket_qua: str


