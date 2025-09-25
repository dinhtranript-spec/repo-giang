from sqlalchemy import Column, String, ForeignKey

from app.models.model_base import Base


class DuAn(Base):
    __tablename__ = "du_an"

    ma_du_an = Column(String(5), primary_key=True)
    ten_du_an = Column(String(5))
    ma_loai_du_an = Column(String(5), ForeignKey("loai_du_an.ma_loai_du_an"), nullable=False)
    ma_nhan_vien = Column(String(5), ForeignKey("nhan_vien.ma_nhan_vien"), nullable=False)
    ma_phong_ban = Column(String(5), ForeignKey("phong_ban.ma_phong_ban"), nullable=False)
    ngay_bat_dau_du_kien = Column(String(5))
    ngay_ket_thuc_du_kien = Column(String(5))
    ngay_bat_dau_thuc_te = Column(String(5))
    ngay_ket_thuc_thuc_te = Column(String(5))


