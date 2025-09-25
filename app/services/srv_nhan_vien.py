from typing import List, Tuple

from fastapi_sqlalchemy import db
from fastapi import HTTPException
from sqlalchemy.orm import Query

from app.models.model_nhan_vien import NhanVien
from app.schemas.sche_nhan_vien import (
    NhanVienCreateRequest,
    NhanVienUpdateRequest,
    NhanVienResponse,
)
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.paging import paginate


class NhanVienService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[NhanVienResponse], MetadataResponse]:
        query: Query = db.session.query(NhanVien)
        items, metadata = paginate(NhanVien, query, pagination, sort)
        data = [
            NhanVienResponse(
                ma_nhan_vien=i.ma_nhan_vien,
                ho_va_ten=i.ho_va_ten,
                sinh_nhat=i.sinh_nhat,
                ngay_tuyen_dung=i.ngay_tuyen_dung,
                so_dien_thoai=i.so_dien_thoai,
            )
            for i in items
        ]
        return data, metadata

    @staticmethod
    def get(ma_nhan_vien: str) -> NhanVienResponse:
        item = db.session.query(NhanVien).get(ma_nhan_vien)
        if not item:
            raise HTTPException(status_code=404, detail="Không tìm thấy nhân viên")
        return NhanVienResponse(
            ma_nhan_vien=item.ma_nhan_vien,
            ho_va_ten=item.ho_va_ten,
            sinh_nhat=item.sinh_nhat,
            ngay_tuyen_dung=item.ngay_tuyen_dung,
            so_dien_thoai=item.so_dien_thoai,
        )

    @staticmethod
    def create(data: NhanVienCreateRequest) -> NhanVienResponse:
        exist = db.session.query(NhanVien).get(data.ma_nhan_vien)
        if exist:
            raise HTTPException(status_code=409, detail="Mã nhân viên đã tồn tại")
        entity = NhanVien(**data.model_dump())
        db.session.add(entity)
        db.session.commit()
        return NhanVienResponse(
            ma_nhan_vien=entity.ma_nhan_vien,
            ho_va_ten=entity.ho_va_ten,
            sinh_nhat=entity.sinh_nhat,
            ngay_tuyen_dung=entity.ngay_tuyen_dung,
            so_dien_thoai=entity.so_dien_thoai,
        )

    @staticmethod
    def update(ma_nhan_vien: str, data: NhanVienUpdateRequest) -> NhanVienResponse:
        entity = db.session.query(NhanVien).get(ma_nhan_vien)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy nhân viên")
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(entity, field, value)
        db.session.commit()
        return NhanVienResponse(
            ma_nhan_vien=entity.ma_nhan_vien,
            ho_va_ten=entity.ho_va_ten,
            sinh_nhat=entity.sinh_nhat,
            ngay_tuyen_dung=entity.ngay_tuyen_dung,
            so_dien_thoai=entity.so_dien_thoai,
        )

    @staticmethod
    def delete(ma_nhan_vien: str) -> bool:
        entity = db.session.query(NhanVien).get(ma_nhan_vien)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy nhân viên")
        db.session.delete(entity)
        db.session.commit()
        return True


