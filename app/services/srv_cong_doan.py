from typing import List, Tuple

from fastapi_sqlalchemy import db
from fastapi import HTTPException
from sqlalchemy.orm import Query

from app.models.model_cong_doan import CongDoan
from app.models.model_du_an import DuAn
from app.models.model_nhan_vien import NhanVien
from app.models.model_ket_qua import KetQua

from app.schemas.sche_cong_doan import (
    CongDoanCreateRequest,
    CongDoanUpdateRequest,
    CongDoanResponse,
)
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.paging import paginate


class CongDoanService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[CongDoanResponse], MetadataResponse]:
        query: Query = db.session.query(CongDoan)
        items, metadata = paginate(CongDoan, query, pagination, sort)
        data = [
            CongDoanResponse(
                ma_cong_doan=i.ma_cong_doan,
                ma_cong_doan_truoc_do=i.ma_cong_doan_truoc_do,
                ma_du_an=i.ma_du_an,
                ma_nhan_vien=i.ma_nhan_vien,
                ngay_bat_dau_du_kien=i.ngay_bat_dau_du_kien,
                ngay_ket_thuc_du_kien=i.ngay_ket_thuc_du_kien,
                ngay_bat_dau_thuc_te=i.ngay_bat_dau_thuc_te,
                ngay_ket_thuc_thuc_te=i.ngay_ket_thuc_thuc_te,
                ma_ket_qua=i.ma_ket_qua,
            )
            for i in items
        ]
        return data, metadata

    @staticmethod
    def get(ma_cong_doan: str) -> CongDoanResponse:
        item = db.session.query(CongDoan).get(ma_cong_doan)
        if not item:
            raise HTTPException(status_code=404, detail="Không tìm thấy công đoạn")
        return CongDoanResponse(
            ma_cong_doan=item.ma_cong_doan,
            ma_cong_doan_truoc_do=item.ma_cong_doan_truoc_do,
            ma_du_an=item.ma_du_an,
            ma_nhan_vien=item.ma_nhan_vien,
            ngay_bat_dau_du_kien=item.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=item.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=item.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=item.ngay_ket_thuc_thuc_te,
            ma_ket_qua=item.ma_ket_qua,
        )

    @staticmethod
    def create(data: CongDoanCreateRequest) -> CongDoanResponse:
        # validate FK
        if not db.session.query(CongDoan).get(data.ma_cong_doan_truoc_do):
            raise HTTPException(status_code=404, detail="MA_CONG_DOAN_TRUOC_DO không tồn tại")
        if not db.session.query(DuAn).get(data.ma_du_an):
            raise HTTPException(status_code=404, detail="MA_DU_AN không tồn tại")
        if not db.session.query(NhanVien).get(data.ma_nhan_vien):
            raise HTTPException(status_code=404, detail="MA_NHAN_VIEN không tồn tại")
        if not db.session.query(KetQua).get(data.ma_ket_qua):
            raise HTTPException(status_code=404, detail="MA_KET_QUA không tồn tại")

        exist = db.session.query(CongDoan).get(data.ma_cong_doan)
        if exist:
            raise HTTPException(status_code=409, detail="Mã công đoạn đã tồn tại")

        entity = CongDoan(**data.model_dump())
        db.session.add(entity)
        db.session.commit()
        return CongDoanResponse(
            ma_cong_doan=entity.ma_cong_doan,
            ma_cong_doan_truoc_do=entity.ma_cong_doan_truoc_do,
            ma_du_an=entity.ma_du_an,
            ma_nhan_vien=entity.ma_nhan_vien,
            ngay_bat_dau_du_kien=entity.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=entity.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=entity.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=entity.ngay_ket_thuc_thuc_te,
            ma_ket_qua=entity.ma_ket_qua,
        )

    @staticmethod
    def update(ma_cong_doan: str, data: CongDoanUpdateRequest) -> CongDoanResponse:
        entity = db.session.query(CongDoan).get(ma_cong_doan)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy công đoạn")
        payload = data.model_dump(exclude_unset=True)
        if "ma_cong_doan_truoc_do" in payload and payload["ma_cong_doan_truoc_do"] is not None:
            if not db.session.query(CongDoan).get(payload["ma_cong_doan_truoc_do"]):
                raise HTTPException(status_code=404, detail="MA_CONG_DOAN_TRUOC_DO không tồn tại")
        if "ma_du_an" in payload and payload["ma_du_an"] is not None:
            if not db.session.query(DuAn).get(payload["ma_du_an"]):
                raise HTTPException(status_code=404, detail="MA_DU_AN không tồn tại")
        if "ma_nhan_vien" in payload and payload["ma_nhan_vien"] is not None:
            if not db.session.query(NhanVien).get(payload["ma_nhan_vien"]):
                raise HTTPException(status_code=404, detail="MA_NHAN_VIEN không tồn tại")
        if "ma_ket_qua" in payload and payload["ma_ket_qua"] is not None:
            if not db.session.query(KetQua).get(payload["ma_ket_qua"]):
                raise HTTPException(status_code=404, detail="MA_KET_QUA không tồn tại")

        for field, value in payload.items():
            setattr(entity, field, value)
        db.session.commit()
        return CongDoanResponse(
            ma_cong_doan=entity.ma_cong_doan,
            ma_cong_doan_truoc_do=entity.ma_cong_doan_truoc_do,
            ma_du_an=entity.ma_du_an,
            ma_nhan_vien=entity.ma_nhan_vien,
            ngay_bat_dau_du_kien=entity.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=entity.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=entity.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=entity.ngay_ket_thuc_thuc_te,
            ma_ket_qua=entity.ma_ket_qua,
        )

    @staticmethod
    def delete(ma_cong_doan: str) -> bool:
        entity = db.session.query(CongDoan).get(ma_cong_doan)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy công đoạn")
        db.session.delete(entity)
        db.session.commit()
        return True


