from sqlalchemy import Column, String, ForeignKey, PrimaryKeyConstraint

from app.models.model_base import Base


class Luong(Base):
    __tablename__ = "luong"

    ma_nhan_vien = Column(String(5), ForeignKey("nhan_vien.ma_nhan_vien"), nullable=False)
    ma_bac_luong = Column(String(5), ForeignKey("bac_luong.ma_bac_luong"), nullable=False)
    he_so_luong = Column(String(5), nullable=False)
    ngay_bat_dau = Column(String(5), nullable=False)
    ngay_ket_thuc = Column(String(5))

    __table_args__ = (
        PrimaryKeyConstraint("ma_nhan_vien", "ma_bac_luong", name="luong_pk"),
    )


