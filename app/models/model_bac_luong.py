from sqlalchemy import Column, String

from app.models.model_base import Base


class BacLuong(Base):
    __tablename__ = "bac_luong"

    ma_bac_luong = Column(String(5), primary_key=True)
    luong = Column(String(5), nullable=False)


