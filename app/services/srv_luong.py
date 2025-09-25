from typing import List, Tuple

from fastapi_sqlalchemy import db
from fastapi import HTTPException
from sqlalchemy.orm import Query

from app.models.model_luong import Luong
from app.models.model_nhan_vien import NhanVien
from app.models.model_bac_luong import BacLuong

from app.schemas.sche_luong import LuongCreateRequest, LuongUpdateRequest, LuongResponse
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.paging import paginate


class LuongService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[LuongResponse], MetadataResponse]:
        query: Query = db.session.query(Luong)
        items, metadata = paginate(Luong, query, pagination, sort)
        data = [
            LuongResponse(
                ma_nhan_vien=i.ma_nhan_vien,
                ma_bac_luong=i.ma_bac_luong,
                he_so_luong=i.he_so_luong,
                ngay_bat_dau=i.ngay_bat_dau,
                ngay_ket_thuc=i.ngay_ket_thuc,
            )
            for i in items
        ]
        return data, metadata

    @staticmethod
    def get(ma_nhan_vien: str, ma_bac_luong: str) -> LuongResponse:
        item = (
            db.session.query(Luong)
            .filter(
                Luong.ma_nhan_vien == ma_nhan_vien,
                Luong.ma_bac_luong == ma_bac_luong,
            )
            .first()
        )
        if not item:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
        return LuongResponse(
            ma_nhan_vien=item.ma_nhan_vien,
            ma_bac_luong=item.ma_bac_luong,
            he_so_luong=item.he_so_luong,
            ngay_bat_dau=item.ngay_bat_dau,
            ngay_ket_thuc=item.ngay_ket_thuc,
        )

    @staticmethod
    def create(data: LuongCreateRequest) -> LuongResponse:
        if not db.session.query(NhanVien).get(data.ma_nhan_vien):
            raise HTTPException(status_code=404, detail="MA_NHAN_VIEN không tồn tại")
        if not db.session.query(BacLuong).get(data.ma_bac_luong):
            raise HTTPException(status_code=404, detail="MA_BAC_LUONG không tồn tại")
        exist = (
            db.session.query(Luong)
            .filter(
                Luong.ma_nhan_vien == data.ma_nhan_vien,
                Luong.ma_bac_luong == data.ma_bac_luong,
            )
            .first()
        )
        if exist:
            raise HTTPException(status_code=409, detail="Bản ghi đã tồn tại")
        entity = Luong(**data.model_dump())
        db.session.add(entity)
        db.session.commit()
        return LuongResponse(
            ma_nhan_vien=entity.ma_nhan_vien,
            ma_bac_luong=entity.ma_bac_luong,
            he_so_luong=entity.he_so_luong,
            ngay_bat_dau=entity.ngay_bat_dau,
            ngay_ket_thuc=entity.ngay_ket_thuc,
        )

    @staticmethod
    def update(
        ma_nhan_vien: str,
        ma_bac_luong: str,
        data: LuongUpdateRequest,
    ) -> LuongResponse:
        entity = (
            db.session.query(Luong)
            .filter(
                Luong.ma_nhan_vien == ma_nhan_vien,
                Luong.ma_bac_luong == ma_bac_luong,
            )
            .first()
        )
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(entity, field, value)
        db.session.commit()
        return LuongResponse(
            ma_nhan_vien=entity.ma_nhan_vien,
            ma_bac_luong=entity.ma_bac_luong,
            he_so_luong=entity.he_so_luong,
            ngay_bat_dau=entity.ngay_bat_dau,
            ngay_ket_thuc=entity.ngay_ket_thuc,
        )

    @staticmethod
    def delete(ma_nhan_vien: str, ma_bac_luong: str) -> bool:
        entity = (
            db.session.query(Luong)
            .filter(
                Luong.ma_nhan_vien == ma_nhan_vien,
                Luong.ma_bac_luong == ma_bac_luong,
            )
            .first()
        )
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
        db.session.delete(entity)
        db.session.commit()
        return True


