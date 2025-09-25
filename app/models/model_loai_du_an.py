from sqlalchemy import Column, String

from app.models.model_base import Base


class LoaiDuAn(Base):
    __tablename__ = "loai_du_an"

    ma_loai_du_an = Column(String(5), primary_key=True)
    ten_loai_du_an = Column(String(5), nullable=False)
    so_luong_nguoi_toi_da = Column(String(5), nullable=False)


