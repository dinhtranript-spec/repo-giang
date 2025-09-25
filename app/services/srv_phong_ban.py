from typing import List, Tuple

from fastapi_sqlalchemy import db
from fastapi import HTTPException
from sqlalchemy.orm import Query

from app.models.model_phong_ban import PhongBan
from app.schemas.sche_phong_ban import (
    PhongBanCreateRequest,
    PhongBanUpdateRequest,
    PhongBanResponse,
)
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.paging import paginate


class PhongBanService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[PhongBanResponse], MetadataResponse]:
        query: Query = db.session.query(PhongBan)
        items, metadata = paginate(PhongBan, query, pagination, sort)
        data = [
            PhongBanResponse(
                ma_phong_ban=i.ma_phong_ban,
                ten_phong_ban=i.ten_phong_ban,
                ngay_thanh_lap=i.ngay_thanh_lap,
            )
            for i in items
        ]
        return data, metadata

    @staticmethod
    def get(ma_phong_ban: str) -> PhongBanResponse:
        item = db.session.query(PhongBan).get(ma_phong_ban)
        if not item:
            raise HTTPException(status_code=404, detail="Không tìm thấy phòng ban")
        return PhongBanResponse(
            ma_phong_ban=item.ma_phong_ban,
            ten_phong_ban=item.ten_phong_ban,
            ngay_thanh_lap=item.ngay_thanh_lap,
        )

    @staticmethod
    def create(data: PhongBanCreateRequest) -> PhongBanResponse:
        exist = db.session.query(PhongBan).get(data.ma_phong_ban)
        if exist:
            raise HTTPException(status_code=409, detail="Mã phòng ban đã tồn tại")
        entity = PhongBan(**data.model_dump())
        db.session.add(entity)
        db.session.commit()
        return PhongBanResponse(
            ma_phong_ban=entity.ma_phong_ban,
            ten_phong_ban=entity.ten_phong_ban,
            ngay_thanh_lap=entity.ngay_thanh_lap,
        )

    @staticmethod
    def update(ma_phong_ban: str, data: PhongBanUpdateRequest) -> PhongBanResponse:
        entity = db.session.query(PhongBan).get(ma_phong_ban)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy phòng ban")
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(entity, field, value)
        db.session.commit()
        return PhongBanResponse(
            ma_phong_ban=entity.ma_phong_ban,
            ten_phong_ban=entity.ten_phong_ban,
            ngay_thanh_lap=entity.ngay_thanh_lap,
        )

    @staticmethod
    def delete(ma_phong_ban: str) -> bool:
        entity = db.session.query(PhongBan).get(ma_phong_ban)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy phòng ban")
        db.session.delete(entity)
        db.session.commit()
        return True


