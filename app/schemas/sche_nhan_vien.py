from typing import Optional
from pydantic import BaseModel, Field


class NhanVienCreateRequest(BaseModel):
    ma_nhan_vien: str = Field(max_length=5)
    ho_va_ten: str = Field(max_length=5)
    sinh_nhat: str = Field(max_length=5)
    ngay_tuyen_dung: str = Field(max_length=5)
    so_dien_thoai: Optional[str] = Field(default=None, max_length=5)


class NhanVienUpdateRequest(BaseModel):
    ho_va_ten: Optional[str] = Field(default=None, max_length=5)
    sinh_nhat: Optional[str] = Field(default=None, max_length=5)
    ngay_tuyen_dung: Optional[str] = Field(default=None, max_length=5)
    so_dien_thoai: Optional[str] = Field(default=None, max_length=5)


class NhanVienResponse(BaseModel):
    ma_nhan_vien: str
    ho_va_ten: str
    sinh_nhat: str
    ngay_tuyen_dung: str
    so_dien_thoai: Optional[str] = None


