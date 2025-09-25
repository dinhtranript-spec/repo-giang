from sqlalchemy import Column, String, ForeignKey, PrimaryKeyConstraint

from app.models.model_base import Base


class CongViecNhanVien(Base):
    __tablename__ = "cong_viec_nhan_vien"

    ma_nhan_vien = Column(String(5), ForeignKey("nhan_vien.ma_nhan_vien"), nullable=False)
    ma_cong_viec = Column(String(5), ForeignKey("cong_viec.ma_cong_viec"), nullable=False)
    ma_ket_qua = Column(String(5), ForeignKey("ket_qua.ma_ket_qua"), nullable=False)
    ngay_bat_dau_du_kien = Column(String(5))
    ngay_ket_thuc_du_kien = Column(String(5))
    ngay_bat_dau_thuc_te = Column(String(5))
    ngay_ket_thuc_thuc_te = Column(String(5))

    __table_args__ = (
        PrimaryKeyConstraint("ma_nhan_vien", "ma_cong_viec", name="cong_viec_nhan_vien_pk"),
    )


