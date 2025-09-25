from sqlalchemy import Column, String, ForeignKey, PrimaryKeyConstraint

from app.models.model_base import Base


class PhongBanNhanVien(Base):
    __tablename__ = "phong_ban_nhan_vien"

    ma_phong_ban = Column(String(5), ForeignKey("phong_ban.ma_phong_ban"), nullable=False)
    ma_nhan_vien = Column(String(5), ForeignKey("nhan_vien.ma_nhan_vien"), nullable=False)
    ma_vi_tri = Column(String(5), ForeignKey("vi_tri.ma_vi_tri"), nullable=False)
    ngay_bat_dau = Column(String(5), nullable=False)
    ngay_ket_thuc = Column(String(5))

    __table_args__ = (
        PrimaryKeyConstraint("ma_vi_tri", "ma_phong_ban", "ma_nhan_vien", "ngay_bat_dau", name="phong_ban_nhan_vien_pk"),
    )


