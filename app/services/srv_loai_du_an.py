from typing import List, Tuple

from fastapi_sqlalchemy import db
from fastapi import HTTPException
from sqlalchemy.orm import Query

from app.models.model_loai_du_an import LoaiDuAn
from app.schemas.sche_loai_du_an import (
    LoaiDuAnCreateRequest,
    LoaiDuAnUpdateRequest,
    LoaiDuAnResponse,
)
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.paging import paginate


class LoaiDuAnService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[LoaiDuAnResponse], MetadataResponse]:
        query: Query = db.session.query(LoaiDuAn)
        items, metadata = paginate(LoaiDuAn, query, pagination, sort)
        data = [
            LoaiDuAnResponse(
                ma_loai_du_an=i.ma_loai_du_an,
                ten_loai_du_an=i.ten_loai_du_an,
                so_luong_nguoi_toi_da=i.so_luong_nguoi_toi_da,
            )
            for i in items
        ]
        return data, metadata

    @staticmethod
    def get(ma_loai_du_an: str) -> LoaiDuAnResponse:
        item = db.session.query(LoaiDuAn).get(ma_loai_du_an)
        if not item:
            raise HTTPException(status_code=404, detail="Không tìm thấy loại dự án")
        return LoaiDuAnResponse(
            ma_loai_du_an=item.ma_loai_du_an,
            ten_loai_du_an=item.ten_loai_du_an,
            so_luong_nguoi_toi_da=item.so_luong_nguoi_toi_da,
        )

    @staticmethod
    def create(data: LoaiDuAnCreateRequest) -> LoaiDuAnResponse:
        exist = db.session.query(LoaiDuAn).get(data.ma_loai_du_an)
        if exist:
            raise HTTPException(status_code=409, detail="Mã loại dự án đã tồn tại")
        entity = LoaiDuAn(**data.model_dump())
        db.session.add(entity)
        db.session.commit()
        return LoaiDuAnResponse(
            ma_loai_du_an=entity.ma_loai_du_an,
            ten_loai_du_an=entity.ten_loai_du_an,
            so_luong_nguoi_toi_da=entity.so_luong_nguoi_toi_da,
        )

    @staticmethod
    def update(ma_loai_du_an: str, data: LoaiDuAnUpdateRequest) -> LoaiDuAnResponse:
        entity = db.session.query(LoaiDuAn).get(ma_loai_du_an)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy loại dự án")
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(entity, field, value)
        db.session.commit()
        return LoaiDuAnResponse(
            ma_loai_du_an=entity.ma_loai_du_an,
            ten_loai_du_an=entity.ten_loai_du_an,
            so_luong_nguoi_toi_da=entity.so_luong_nguoi_toi_da,
        )

    @staticmethod
    def delete(ma_loai_du_an: str) -> bool:
        entity = db.session.query(LoaiDuAn).get(ma_loai_du_an)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy loại dự án")
        db.session.delete(entity)
        db.session.commit()
        return True


