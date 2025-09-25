from sqlalchemy import Column, String, ForeignKey, PrimaryKeyConstraint

from app.models.model_base import Base


class CongDoanNhanVien(Base):
    __tablename__ = "cong_doan_nhan_vien"

    ma_cong_doan = Column(String(5), ForeignKey("cong_doan.ma_cong_doan"), nullable=False)
    ma_nhan_vien = Column(String(5), ForeignKey("nhan_vien.ma_nhan_vien"), nullable=False)
    ma_ket_qua = Column(String(5), ForeignKey("ket_qua.ma_ket_qua"), nullable=False)
    ngay_bat_dau_du_kien = Column(String(5), nullable=False)
    ngay_ket_thuc_du_kien = Column(String(5))
    ngay_bat_dau_thuc_te = Column(String(5))
    ngay_ket_thuc_thuc_te = Column(String(5))
    ma_du_an = Column(String(5), ForeignKey("du_an.ma_du_an"), nullable=False)

    __table_args__ = (
        PrimaryKeyConstraint("ma_cong_doan", "ma_nhan_vien", "ma_du_an", name="cong_doan_nhan_vien_pk"),
    )


