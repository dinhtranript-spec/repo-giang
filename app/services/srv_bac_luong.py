from typing import List, Tuple

from fastapi_sqlalchemy import db
from sqlalchemy.orm import Query

from app.models.model_bac_luong import BacLuong
from app.schemas.sche_bac_luong import (
    BacLuongCreateRequest,
    BacLuongUpdateRequest,
    BacLuongResponse,
)
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.exception_handler import ExceptionType
from app.utils.paging import paginate


class BacLuongService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[BacLuongResponse], MetadataResponse]:
        query: Query = db.session.query(BacLuong)
        items, metadata = paginate(BacLuong, query, pagination, sort)
        data = [BacLuongResponse(**{"ma_bac_luong": i.ma_bac_luong, "luong": i.luong}) for i in items]
        return data, metadata

    @staticmethod
    def get(ma_bac_luong: str) -> BacLuongResponse:
        item = db.session.query(BacLuong).get(ma_bac_luong)
        if not item:
            raise Exception(ExceptionType.NOT_FOUND)
        return BacLuongResponse(ma_bac_luong=item.ma_bac_luong, luong=item.luong)

    @staticmethod
    def create(data: BacLuongCreateRequest) -> BacLuongResponse:
        exist = db.session.query(BacLuong).get(data.ma_bac_luong)
        if exist:
            raise Exception(ExceptionType.CONFLICT)
        entity = BacLuong(ma_bac_luong=data.ma_bac_luong, luong=data.luong)
        db.session.add(entity)
        db.session.commit()
        return BacLuongResponse(ma_bac_luong=entity.ma_bac_luong, luong=entity.luong)

    @staticmethod
    def update(ma_bac_luong: str, data: BacLuongUpdateRequest) -> BacLuongResponse:
        entity = db.session.query(BacLuong).get(ma_bac_luong)
        if not entity:
            raise Exception(ExceptionType.NOT_FOUND)
        if data.luong is not None:
            entity.luong = data.luong
        db.session.commit()
        return BacLuongResponse(ma_bac_luong=entity.ma_bac_luong, luong=entity.luong)

    @staticmethod
    def delete(ma_bac_luong: str) -> bool:
        entity = db.session.query(BacLuong).get(ma_bac_luong)
        if not entity:
            raise Exception(ExceptionType.NOT_FOUND)
        db.session.delete(entity)
        db.session.commit()
        return True


