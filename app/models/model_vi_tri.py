from sqlalchemy import Column, String

from app.models.model_base import Base


class ViTri(Base):
    __tablename__ = "vi_tri"

    ma_vi_tri = Column(String(5), primary_key=True)
    ten_vi_tri = Column(String(5), nullable=False)
    luong = Column(String(5), nullable=False)


