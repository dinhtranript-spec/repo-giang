from typing import List, Tuple

from fastapi_sqlalchemy import db
from fastapi import HTTPException
from sqlalchemy.orm import Query

from app.models.model_cong_viec_nhan_vien import CongViecNhanVien
from app.models.model_cong_viec import CongViec
from app.models.model_nhan_vien import NhanVien
from app.models.model_ket_qua import KetQua

from app.schemas.sche_cong_viec_nhan_vien import (
    CongViecNhanVienCreateRequest,
    CongViecNhanVienUpdateRequest,
    CongViecNhanVienResponse,
)
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.paging import paginate


class CongViecNhanVienService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[CongViecNhanVienResponse], MetadataResponse]:
        query: Query = db.session.query(CongViecNhanVien)
        items, metadata = paginate(CongViecNhanVien, query, pagination, sort)
        data = [
            CongViecNhanVienResponse(
                ma_nhan_vien=i.ma_nhan_vien,
                ma_cong_viec=i.ma_cong_viec,
                ma_ket_qua=i.ma_ket_qua,
                ngay_bat_dau_du_kien=i.ngay_bat_dau_du_kien,
                ngay_ket_thuc_du_kien=i.ngay_ket_thuc_du_kien,
                ngay_bat_dau_thuc_te=i.ngay_bat_dau_thuc_te,
                ngay_ket_thuc_thuc_te=i.ngay_ket_thuc_thuc_te,
            )
            for i in items
        ]
        return data, metadata

    @staticmethod
    def get(ma_nhan_vien: str, ma_cong_viec: str) -> CongViecNhanVienResponse:
        item = (
            db.session.query(CongViecNhanVien)
            .filter(
                CongViecNhanVien.ma_nhan_vien == ma_nhan_vien,
                CongViecNhanVien.ma_cong_viec == ma_cong_viec,
            )
            .first()
        )
        if not item:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
        return CongViecNhanVienResponse(
            ma_nhan_vien=item.ma_nhan_vien,
            ma_cong_viec=item.ma_cong_viec,
            ma_ket_qua=item.ma_ket_qua,
            ngay_bat_dau_du_kien=item.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=item.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=item.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=item.ngay_ket_thuc_thuc_te,
        )

    @staticmethod
    def create(data: CongViecNhanVienCreateRequest) -> CongViecNhanVienResponse:
        # validate FKs
        if not db.session.query(NhanVien).get(data.ma_nhan_vien):
            raise HTTPException(status_code=404, detail="MA_NHAN_VIEN không tồn tại")
        if not db.session.query(CongViec).get(data.ma_cong_viec):
            raise HTTPException(status_code=404, detail="MA_CONG_VIEC không tồn tại")
        if not db.session.query(KetQua).get(data.ma_ket_qua):
            raise HTTPException(status_code=404, detail="MA_KET_QUA không tồn tại")

        exist = (
            db.session.query(CongViecNhanVien)
            .filter(
                CongViecNhanVien.ma_nhan_vien == data.ma_nhan_vien,
                CongViecNhanVien.ma_cong_viec == data.ma_cong_viec,
            )
            .first()
        )
        if exist:
            raise HTTPException(status_code=409, detail="Bản ghi đã tồn tại")
        entity = CongViecNhanVien(**data.model_dump())
        db.session.add(entity)
        db.session.commit()
        return CongViecNhanVienResponse(
            ma_nhan_vien=entity.ma_nhan_vien,
            ma_cong_viec=entity.ma_cong_viec,
            ma_ket_qua=entity.ma_ket_qua,
            ngay_bat_dau_du_kien=entity.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=entity.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=entity.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=entity.ngay_ket_thuc_thuc_te,
        )

    @staticmethod
    def update(
        ma_nhan_vien: str,
        ma_cong_viec: str,
        data: CongViecNhanVienUpdateRequest,
    ) -> CongViecNhanVienResponse:
        entity = (
            db.session.query(CongViecNhanVien)
            .filter(
                CongViecNhanVien.ma_nhan_vien == ma_nhan_vien,
                CongViecNhanVien.ma_cong_viec == ma_cong_viec,
            )
            .first()
        )
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
        payload = data.model_dump(exclude_unset=True)
        if "ma_ket_qua" in payload and payload["ma_ket_qua"] is not None:
            if not db.session.query(KetQua).get(payload["ma_ket_qua"]):
                raise HTTPException(status_code=404, detail="MA_KET_QUA không tồn tại")
        for field, value in payload.items():
            setattr(entity, field, value)
        db.session.commit()
        return CongViecNhanVienResponse(
            ma_nhan_vien=entity.ma_nhan_vien,
            ma_cong_viec=entity.ma_cong_viec,
            ma_ket_qua=entity.ma_ket_qua,
            ngay_bat_dau_du_kien=entity.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=entity.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=entity.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=entity.ngay_ket_thuc_thuc_te,
        )

    @staticmethod
    def delete(ma_nhan_vien: str, ma_cong_viec: str) -> bool:
        entity = (
            db.session.query(CongViecNhanVien)
            .filter(
                CongViecNhanVien.ma_nhan_vien == ma_nhan_vien,
                CongViecNhanVien.ma_cong_viec == ma_cong_viec,
            )
            .first()
        )
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
        db.session.delete(entity)
        db.session.commit()
        return True


