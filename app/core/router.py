import pkgutil
from importlib import import_module
from fastapi import APIRouter
from app.api import (
    api_auth,
    api_healthcheck,
    api_bac_luong,
    api_cong_doan_nhan_vien,
    api_cong_doan,
    api_cong_viec,
    api_cong_viec_nhan_vien,
    api_du_an,
    api_ket_qua,
    api_loai_du_an,
    api_luong,
    api_nhan_vien,
    api_phong_ban,
    api_phong_ban_nhan_vien,
    api_vi_tri,
)
from app.core.config import settings
import app.api as root_api

router = APIRouter()

router.include_router(api_healthcheck.router, tags=["[Current] Health Check"])
router.include_router(api_auth.router, tags=["[Current] Auth"])
router.include_router(api_bac_luong.router, tags=["[Current] Bac Luong"])
router.include_router(api_cong_doan_nhan_vien.router, tags=["[Current] Cong Doan Nhan Vien"])
router.include_router(api_cong_doan.router, tags=["[Current] Cong Doan"])
router.include_router(api_cong_viec.router, tags=["[Current] Cong Viec"])
router.include_router(api_cong_viec_nhan_vien.router, tags=["[Current] Cong Viec Nhan Vien"])
router.include_router(api_du_an.router, tags=["[Current] Du An"])
router.include_router(api_ket_qua.router, tags=["[Current] Ket Qua"])
router.include_router(api_loai_du_an.router, tags=["[Current] Loai Du An"])
router.include_router(api_luong.router, tags=["[Current] Luong"])
router.include_router(api_nhan_vien.router, tags=["[Current] Nhan Vien"])
router.include_router(api_phong_ban.router, tags=["[Current] Phong Ban"])
router.include_router(api_phong_ban_nhan_vien.router, tags=["[Current] Phong Ban Nhan Vien"])
router.include_router(api_vi_tri.router, tags=["[Current] Vi Tri"])

for finder, subpackage_name, is_pkg in pkgutil.iter_modules(root_api.__path__):
    if is_pkg and subpackage_name.startswith("v"):
        subpackage = import_module(f"{root_api.__name__}.{subpackage_name}")
        for _, module_name, _ in pkgutil.iter_modules(subpackage.__path__):
            api_module = import_module(f"{subpackage.__name__}.{module_name}")
            version_router = getattr(api_module, "router", None)
            if version_router:
                if subpackage_name == settings.API_VERSION:
                    router.include_router(
                        version_router, tags=[f"[Current] {subpackage_name} - {module_name}"]
                    )
                router.include_router(
                    version_router,
                    tags=[f"{subpackage_name} - {module_name}"],
                    prefix=f"/{subpackage_name}",
                )
