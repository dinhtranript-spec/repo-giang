from typing import List, Tuple

from fastapi_sqlalchemy import db
from fastapi import HTTPException
from sqlalchemy.orm import Query

from app.models.model_ket_qua import KetQua
from app.schemas.sche_ket_qua import KetQuaCreateRequest, KetQuaUpdateRequest, KetQuaResponse
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.paging import paginate


class KetQuaService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[KetQuaResponse], MetadataResponse]:
        query: Query = db.session.query(KetQua)
        items, metadata = paginate(KetQua, query, pagination, sort)
        data = [KetQuaResponse(ma_ket_qua=i.ma_ket_qua, ket_qua=i.ket_qua) for i in items]
        return data, metadata

    @staticmethod
    def get(ma_ket_qua: str) -> KetQuaResponse:
        item = db.session.query(KetQua).get(ma_ket_qua)
        if not item:
            raise HTTPException(status_code=404, detail="Không tìm thấy kết quả")
        return KetQuaResponse(ma_ket_qua=item.ma_ket_qua, ket_qua=item.ket_qua)

    @staticmethod
    def create(data: KetQuaCreateRequest) -> KetQuaResponse:
        exist = db.session.query(KetQua).get(data.ma_ket_qua)
        if exist:
            raise HTTPException(status_code=409, detail="Mã kết quả đã tồn tại")
        entity = KetQua(**data.model_dump())
        db.session.add(entity)
        db.session.commit()
        return KetQuaResponse(ma_ket_qua=entity.ma_ket_qua, ket_qua=entity.ket_qua)

    @staticmethod
    def update(ma_ket_qua: str, data: KetQuaUpdateRequest) -> KetQuaResponse:
        entity = db.session.query(KetQua).get(ma_ket_qua)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy kết quả")
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(entity, field, value)
        db.session.commit()
        return KetQuaResponse(ma_ket_qua=entity.ma_ket_qua, ket_qua=entity.ket_qua)

    @staticmethod
    def delete(ma_ket_qua: str) -> bool:
        entity = db.session.query(KetQua).get(ma_ket_qua)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy kết quả")
        db.session.delete(entity)
        db.session.commit()
        return True


