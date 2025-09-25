from typing import List, Tuple

from fastapi_sqlalchemy import db
from fastapi import HTTPException
from sqlalchemy.orm import Query

from app.models.model_phong_ban_nhan_vien import PhongBanNhanVien
from app.models.model_phong_ban import PhongBan
from app.models.model_nhan_vien import NhanVien
from app.models.model_vi_tri import ViTri

from app.schemas.sche_phong_ban_nhan_vien import (
    PhongBanNhanVienCreateRequest,
    PhongBanNhanVienUpdateRequest,
    PhongBanNhanVienResponse,
)
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.paging import paginate


class PhongBanNhanVienService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[PhongBanNhanVienResponse], MetadataResponse]:
        query: Query = db.session.query(PhongBanNhanVien)
        items, metadata = paginate(PhongBanNhanVien, query, pagination, sort)
        data = [
            PhongBanNhanVienResponse(
                ma_phong_ban=i.ma_phong_ban,
                ma_nhan_vien=i.ma_nhan_vien,
                ma_vi_tri=i.ma_vi_tri,
                ngay_bat_dau=i.ngay_bat_dau,
                ngay_ket_thuc=i.ngay_ket_thuc,
            )
            for i in items
        ]
        return data, metadata

    @staticmethod
    def get(
        ma_vi_tri: str,
        ma_phong_ban: str,
        ma_nhan_vien: str,
        ngay_bat_dau: str,
    ) -> PhongBanNhanVienResponse:
        item = (
            db.session.query(PhongBanNhanVien)
            .filter(
                PhongBanNhanVien.ma_vi_tri == ma_vi_tri,
                PhongBanNhanVien.ma_phong_ban == ma_phong_ban,
                PhongBanNhanVien.ma_nhan_vien == ma_nhan_vien,
                PhongBanNhanVien.ngay_bat_dau == ngay_bat_dau,
            )
            .first()
        )
        if not item:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
        return PhongBanNhanVienResponse(
            ma_phong_ban=item.ma_phong_ban,
            ma_nhan_vien=item.ma_nhan_vien,
            ma_vi_tri=item.ma_vi_tri,
            ngay_bat_dau=item.ngay_bat_dau,
            ngay_ket_thuc=item.ngay_ket_thuc,
        )

    @staticmethod
    def create(data: PhongBanNhanVienCreateRequest) -> PhongBanNhanVienResponse:
        if not db.session.query(PhongBan).get(data.ma_phong_ban):
            raise HTTPException(status_code=404, detail="MA_PHONG_BAN không tồn tại")
        if not db.session.query(NhanVien).get(data.ma_nhan_vien):
            raise HTTPException(status_code=404, detail="MA_NHAN_VIEN không tồn tại")
        if not db.session.query(ViTri).get(data.ma_vi_tri):
            raise HTTPException(status_code=404, detail="MA_VI_TRI không tồn tại")
        exist = (
            db.session.query(PhongBanNhanVien)
            .filter(
                PhongBanNhanVien.ma_vi_tri == data.ma_vi_tri,
                PhongBanNhanVien.ma_phong_ban == data.ma_phong_ban,
                PhongBanNhanVien.ma_nhan_vien == data.ma_nhan_vien,
                PhongBanNhanVien.ngay_bat_dau == data.ngay_bat_dau,
            )
            .first()
        )
        if exist:
            raise HTTPException(status_code=409, detail="Bản ghi đã tồn tại")
        entity = PhongBanNhanVien(**data.model_dump())
        db.session.add(entity)
        db.session.commit()
        return PhongBanNhanVienResponse(
            ma_phong_ban=entity.ma_phong_ban,
            ma_nhan_vien=entity.ma_nhan_vien,
            ma_vi_tri=entity.ma_vi_tri,
            ngay_bat_dau=entity.ngay_bat_dau,
            ngay_ket_thuc=entity.ngay_ket_thuc,
        )

    @staticmethod
    def update(
        ma_vi_tri: str,
        ma_phong_ban: str,
        ma_nhan_vien: str,
        ngay_bat_dau: str,
        data: PhongBanNhanVienUpdateRequest,
    ) -> PhongBanNhanVienResponse:
        entity = (
            db.session.query(PhongBanNhanVien)
            .filter(
                PhongBanNhanVien.ma_vi_tri == ma_vi_tri,
                PhongBanNhanVien.ma_phong_ban == ma_phong_ban,
                PhongBanNhanVien.ma_nhan_vien == ma_nhan_vien,
                PhongBanNhanVien.ngay_bat_dau == ngay_bat_dau,
            )
            .first()
        )
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
        payload = data.model_dump(exclude_unset=True)
        if "ma_phong_ban" in payload and payload["ma_phong_ban"] is not None:
            if not db.session.query(PhongBan).get(payload["ma_phong_ban"]):
                raise HTTPException(status_code=404, detail="MA_PHONG_BAN không tồn tại")
        if "ma_nhan_vien" in payload and payload["ma_nhan_vien"] is not None:
            if not db.session.query(NhanVien).get(payload["ma_nhan_vien"]):
                raise HTTPException(status_code=404, detail="MA_NHAN_VIEN không tồn tại")
        if "ma_vi_tri" in payload and payload["ma_vi_tri"] is not None:
            if not db.session.query(ViTri).get(payload["ma_vi_tri"]):
                raise HTTPException(status_code=404, detail="MA_VI_TRI không tồn tại")
        for field, value in payload.items():
            setattr(entity, field, value)
        db.session.commit()
        return PhongBanNhanVienResponse(
            ma_phong_ban=entity.ma_phong_ban,
            ma_nhan_vien=entity.ma_nhan_vien,
            ma_vi_tri=entity.ma_vi_tri,
            ngay_bat_dau=entity.ngay_bat_dau,
            ngay_ket_thuc=entity.ngay_ket_thuc,
        )

    @staticmethod
    def delete(
        ma_vi_tri: str,
        ma_phong_ban: str,
        ma_nhan_vien: str,
        ngay_bat_dau: str,
    ) -> bool:
        entity = (
            db.session.query(PhongBanNhanVien)
            .filter(
                PhongBanNhanVien.ma_vi_tri == ma_vi_tri,
                PhongBanNhanVien.ma_phong_ban == ma_phong_ban,
                PhongBanNhanVien.ma_nhan_vien == ma_nhan_vien,
                PhongBanNhanVien.ngay_bat_dau == ngay_bat_dau,
            )
            .first()
        )
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
        db.session.delete(entity)
        db.session.commit()
        return True


