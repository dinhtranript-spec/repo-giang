# Import all the models, so that Base has them before being
# imported by Alembic
from app.models.model_base import Base  # noqa
from app.models.model_user import User  # noqa
from app.models.model_bac_luong import BacLuong  # noqa
from app.models.model_ket_qua import KetQua  # noqa
from app.models.model_loai_du_an import LoaiDuAn  # noqa
from app.models.model_phong_ban import PhongBan  # noqa
from app.models.model_nhan_vien import NhanVien  # noqa
from app.models.model_vi_tri import ViTri  # noqa
from app.models.model_du_an import DuAn  # noqa
from app.models.model_cong_doan import CongDoan  # noqa
from app.models.model_cong_doan_nhan_vien import CongDoanNhanVien  # noqa
from app.models.model_cong_viec import CongViec  # noqa
from app.models.model_cong_viec_nhan_vien import CongViecNhanVien  # noqa
from app.models.model_luong import Luong  # noqa
from app.models.model_phong_ban_nhan_vien import PhongBanNhanVien  # noqa
