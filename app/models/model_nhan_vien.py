from sqlalchemy import Column, String

from app.models.model_base import Base


class NhanVien(Base):
    __tablename__ = "nhan_vien"

    ma_nhan_vien = Column(String(5), primary_key=True)
    ho_va_ten = Column(String(5), nullable=False)
    sinh_nhat = Column(String(5), nullable=False)
    ngay_tuyen_dung = Column(String(5), nullable=False)
    so_dien_thoai = Column(String(5))


