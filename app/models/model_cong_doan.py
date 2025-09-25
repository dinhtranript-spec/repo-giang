from sqlalchemy import Column, String, ForeignKey

from app.models.model_base import Base


class CongDoan(Base):
    __tablename__ = "cong_doan"

    ma_cong_doan = Column(String(5), primary_key=True)
    ma_cong_doan_truoc_do = Column(String(5), ForeignKey("cong_doan.ma_cong_doan"), nullable=False)
    ma_du_an = Column(String(5), ForeignKey("du_an.ma_du_an"), nullable=False)
    ma_nhan_vien = Column(String(5), ForeignKey("nhan_vien.ma_nhan_vien"), nullable=False)
    ngay_bat_dau_du_kien = Column(String(5))
    ngay_ket_thuc_du_kien = Column(String(5))
    ngay_bat_dau_thuc_te = Column(String(5))
    ngay_ket_thuc_thuc_te = Column(String(5))
    ma_ket_qua = Column(String(5), ForeignKey("ket_qua.ma_ket_qua"), nullable=False)


