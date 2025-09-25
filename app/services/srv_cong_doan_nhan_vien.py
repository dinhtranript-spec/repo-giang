from typing import List, Tuple

from fastapi_sqlalchemy import db
from fastapi import HTTPException
from sqlalchemy.orm import Query

from app.models.model_cong_doan_nhan_vien import CongDoanNhanVien
from app.models.model_cong_doan import CongDoan
from app.models.model_nhan_vien import NhanVien
from app.models.model_du_an import DuAn
from app.models.model_ket_qua import KetQua
from app.schemas.sche_cong_doan_nhan_vien import (
    CongDoanNhanVienCreateRequest,
    CongDoanNhanVienUpdateRequest,
    CongDoanNhanVienResponse,
)
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.exception_handler import ExceptionType
from app.utils.paging import paginate


class CongDoanNhanVienService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[CongDoanNhanVienResponse], MetadataResponse]:
        query: Query = db.session.query(CongDoanNhanVien)
        items, metadata = paginate(CongDoanNhanVien, query, pagination, sort)
        data = [
            CongDoanNhanVienResponse(
                ma_cong_doan=i.ma_cong_doan,
                ma_nhan_vien=i.ma_nhan_vien,
                ma_du_an=i.ma_du_an,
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
    def get(ma_cong_doan: str, ma_nhan_vien: str, ma_du_an: str) -> CongDoanNhanVienResponse:
        item = (
            db.session.query(CongDoanNhanVien)
            .filter(
                CongDoanNhanVien.ma_cong_doan == ma_cong_doan,
                CongDoanNhanVien.ma_nhan_vien == ma_nhan_vien,
                CongDoanNhanVien.ma_du_an == ma_du_an,
            )
            .first()
        )
        if not item:
            raise Exception(ExceptionType.NOT_FOUND)
        return CongDoanNhanVienResponse(
            ma_cong_doan=item.ma_cong_doan,
            ma_nhan_vien=item.ma_nhan_vien,
            ma_du_an=item.ma_du_an,
            ma_ket_qua=item.ma_ket_qua,
            ngay_bat_dau_du_kien=item.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=item.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=item.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=item.ngay_ket_thuc_thuc_te,
        )

    @staticmethod
    def create(data: CongDoanNhanVienCreateRequest) -> CongDoanNhanVienResponse:
        # validate foreign keys
        if not db.session.query(CongDoan).get(data.ma_cong_doan):
            raise HTTPException(status_code=404, detail="MA_CONG_DOAN không tồn tại")
        if not db.session.query(NhanVien).get(data.ma_nhan_vien):
            raise HTTPException(status_code=404, detail="MA_NHAN_VIEN không tồn tại")
        if not db.session.query(DuAn).get(data.ma_du_an):
            raise HTTPException(status_code=404, detail="MA_DU_AN không tồn tại")
        if not db.session.query(KetQua).get(data.ma_ket_qua):
            raise HTTPException(status_code=404, detail="MA_KET_QUA không tồn tại")

        exist = (
            db.session.query(CongDoanNhanVien)
            .filter(
                CongDoanNhanVien.ma_cong_doan == data.ma_cong_doan,
                CongDoanNhanVien.ma_nhan_vien == data.ma_nhan_vien,
                CongDoanNhanVien.ma_du_an == data.ma_du_an,
            )
            .first()
        )
        if exist:
            raise HTTPException(status_code=409, detail="Bản ghi đã tồn tại")
        entity = CongDoanNhanVien(**data.model_dump())
        db.session.add(entity)
        db.session.commit()
        return CongDoanNhanVienResponse(
            ma_cong_doan=entity.ma_cong_doan,
            ma_nhan_vien=entity.ma_nhan_vien,
            ma_du_an=entity.ma_du_an,
            ma_ket_qua=entity.ma_ket_qua,
            ngay_bat_dau_du_kien=entity.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=entity.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=entity.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=entity.ngay_ket_thuc_thuc_te,
        )

    @staticmethod
    def update(
        ma_cong_doan: str,
        ma_nhan_vien: str,
        ma_du_an: str,
        data: CongDoanNhanVienUpdateRequest,
    ) -> CongDoanNhanVienResponse:
        entity = (
            db.session.query(CongDoanNhanVien)
            .filter(
                CongDoanNhanVien.ma_cong_doan == ma_cong_doan,
                CongDoanNhanVien.ma_nhan_vien == ma_nhan_vien,
                CongDoanNhanVien.ma_du_an == ma_du_an,
            )
            .first()
        )
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
        # validate foreign keys if being changed
        payload = data.model_dump(exclude_unset=True)
        if "ma_ket_qua" in payload and payload["ma_ket_qua"] is not None:
            if not db.session.query(KetQua).get(payload["ma_ket_qua"]):
                raise HTTPException(status_code=404, detail="MA_KET_QUA không tồn tại")
        for field, value in payload.items():
            setattr(entity, field, value)
        db.session.commit()
        return CongDoanNhanVienResponse(
            ma_cong_doan=entity.ma_cong_doan,
            ma_nhan_vien=entity.ma_nhan_vien,
            ma_du_an=entity.ma_du_an,
            ma_ket_qua=entity.ma_ket_qua,
            ngay_bat_dau_du_kien=entity.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=entity.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=entity.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=entity.ngay_ket_thuc_thuc_te,
        )

    @staticmethod
    def delete(ma_cong_doan: str, ma_nhan_vien: str, ma_du_an: str) -> bool:
        entity = (
            db.session.query(CongDoanNhanVien)
            .filter(
                CongDoanNhanVien.ma_cong_doan == ma_cong_doan,
                CongDoanNhanVien.ma_nhan_vien == ma_nhan_vien,
                CongDoanNhanVien.ma_du_an == ma_du_an,
            )
            .first()
        )
        if not entity:
            raise Exception(ExceptionType.NOT_FOUND)
        db.session.delete(entity)
        db.session.commit()
        return True


