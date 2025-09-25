from sqlalchemy import Column, String

from app.models.model_base import Base


class KetQua(Base):
    __tablename__ = "ket_qua"

    ma_ket_qua = Column(String(5), primary_key=True)
    ket_qua = Column(String(5))


