from typing import List, Tuple

from fastapi_sqlalchemy import db
from fastapi import HTTPException
from sqlalchemy.orm import Query

from app.models.model_vi_tri import ViTri
from app.schemas.sche_vi_tri import ViTriCreateRequest, ViTriUpdateRequest, ViTriResponse
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.paging import paginate


class ViTriService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[ViTriResponse], MetadataResponse]:
        query: Query = db.session.query(ViTri)
        items, metadata = paginate(ViTri, query, pagination, sort)
        data = [ViTriResponse(ma_vi_tri=i.ma_vi_tri, ten_vi_tri=i.ten_vi_tri, luong=i.luong) for i in items]
        return data, metadata

    @staticmethod
    def get(ma_vi_tri: str) -> ViTriResponse:
        item = db.session.query(ViTri).get(ma_vi_tri)
        if not item:
            raise HTTPException(status_code=404, detail="Không tìm thấy vị trí")
        return ViTriResponse(ma_vi_tri=item.ma_vi_tri, ten_vi_tri=item.ten_vi_tri, luong=item.luong)

    @staticmethod
    def create(data: ViTriCreateRequest) -> ViTriResponse:
        exist = db.session.query(ViTri).get(data.ma_vi_tri)
        if exist:
            raise HTTPException(status_code=409, detail="Mã vị trí đã tồn tại")
        entity = ViTri(**data.model_dump())
        db.session.add(entity)
        db.session.commit()
        return ViTriResponse(ma_vi_tri=entity.ma_vi_tri, ten_vi_tri=entity.ten_vi_tri, luong=entity.luong)

    @staticmethod
    def update(ma_vi_tri: str, data: ViTriUpdateRequest) -> ViTriResponse:
        entity = db.session.query(ViTri).get(ma_vi_tri)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy vị trí")
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(entity, field, value)
        db.session.commit()
        return ViTriResponse(ma_vi_tri=entity.ma_vi_tri, ten_vi_tri=entity.ten_vi_tri, luong=entity.luong)

    @staticmethod
    def delete(ma_vi_tri: str) -> bool:
        entity = db.session.query(ViTri).get(ma_vi_tri)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy vị trí")
        db.session.delete(entity)
        db.session.commit()
        return True


