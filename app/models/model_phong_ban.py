from sqlalchemy import Column, String

from app.models.model_base import Base


class PhongBan(Base):
    __tablename__ = "phong_ban"

    ma_phong_ban = Column(String(5), primary_key=True)
    ten_phong_ban = Column(String(5), nullable=False)
    ngay_thanh_lap = Column(String(5), nullable=False)


