from sqlalchemy import Column, String

from app.models.model_base import Base


class CongViec(Base):
    __tablename__ = "cong_viec"

    ma_cong_viec = Column(String(5), primary_key=True)
    ngay_bat_dau_du_kien = Column(String(5))
    ngay_ket_thuc_du_kien = Column(String(5))
    ngay_bat_dau_thuc_te = Column(String(5))
    ngay_ket_thuc_thuc_te = Column(String(5))


