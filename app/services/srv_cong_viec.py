from typing import List, Tuple

from fastapi_sqlalchemy import db
from fastapi import HTTPException
from sqlalchemy.orm import Query

from app.models.model_cong_viec import CongViec
from app.schemas.sche_cong_viec import (
    CongViecCreateRequest,
    CongViecUpdateRequest,
    CongViecResponse,
)
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.paging import paginate


class CongViecService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[CongViecResponse], MetadataResponse]:
        query: Query = db.session.query(CongViec)
        items, metadata = paginate(CongViec, query, pagination, sort)
        data = [
            CongViecResponse(
                ma_cong_viec=i.ma_cong_viec,
                ngay_bat_dau_du_kien=i.ngay_bat_dau_du_kien,
                ngay_ket_thuc_du_kien=i.ngay_ket_thuc_du_kien,
                ngay_bat_dau_thuc_te=i.ngay_bat_dau_thuc_te,
                ngay_ket_thuc_thuc_te=i.ngay_ket_thuc_thuc_te,
            )
            for i in items
        ]
        return data, metadata

    @staticmethod
    def get(ma_cong_viec: str) -> CongViecResponse:
        item = db.session.query(CongViec).get(ma_cong_viec)
        if not item:
            raise HTTPException(status_code=404, detail="Không tìm thấy công việc")
        return CongViecResponse(
            ma_cong_viec=item.ma_cong_viec,
            ngay_bat_dau_du_kien=item.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=item.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=item.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=item.ngay_ket_thuc_thuc_te,
        )

    @staticmethod
    def create(data: CongViecCreateRequest) -> CongViecResponse:
        exist = db.session.query(CongViec).get(data.ma_cong_viec)
        if exist:
            raise HTTPException(status_code=409, detail="Mã công việc đã tồn tại")
        entity = CongViec(**data.model_dump())
        db.session.add(entity)
        db.session.commit()
        return CongViecResponse(
            ma_cong_viec=entity.ma_cong_viec,
            ngay_bat_dau_du_kien=entity.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=entity.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=entity.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=entity.ngay_ket_thuc_thuc_te,
        )

    @staticmethod
    def update(ma_cong_viec: str, data: CongViecUpdateRequest) -> CongViecResponse:
        entity = db.session.query(CongViec).get(ma_cong_viec)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy công việc")
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(entity, field, value)
        db.session.commit()
        return CongViecResponse(
            ma_cong_viec=entity.ma_cong_viec,
            ngay_bat_dau_du_kien=entity.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=entity.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=entity.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=entity.ngay_ket_thuc_thuc_te,
        )

    @staticmethod
    def delete(ma_cong_viec: str) -> bool:
        entity = db.session.query(CongViec).get(ma_cong_viec)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy công việc")
        db.session.delete(entity)
        db.session.commit()
        return True


