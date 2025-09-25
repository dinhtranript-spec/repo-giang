from typing import List, Tuple

from fastapi_sqlalchemy import db
from fastapi import HTTPException
from sqlalchemy.orm import Query

from app.models.model_du_an import DuAn
from app.models.model_loai_du_an import LoaiDuAn
from app.models.model_nhan_vien import NhanVien
from app.models.model_phong_ban import PhongBan

from app.schemas.sche_du_an import DuAnCreateRequest, DuAnUpdateRequest, DuAnResponse
from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_response import MetadataResponse
from app.utils.paging import paginate


class DuAnService(object):
    __instance = None

    @staticmethod
    def list(
        pagination: PaginationParams | None,
        sort: SortParams | None,
    ) -> Tuple[List[DuAnResponse], MetadataResponse]:
        query: Query = db.session.query(DuAn)
        items, metadata = paginate(DuAn, query, pagination, sort)
        data = [
            DuAnResponse(
                ma_du_an=i.ma_du_an,
                ten_du_an=i.ten_du_an,
                ma_loai_du_an=i.ma_loai_du_an,
                ma_nhan_vien=i.ma_nhan_vien,
                ma_phong_ban=i.ma_phong_ban,
                ngay_bat_dau_du_kien=i.ngay_bat_dau_du_kien,
                ngay_ket_thuc_du_kien=i.ngay_ket_thuc_du_kien,
                ngay_bat_dau_thuc_te=i.ngay_bat_dau_thuc_te,
                ngay_ket_thuc_thuc_te=i.ngay_ket_thuc_thuc_te,
            )
            for i in items
        ]
        return data, metadata

    @staticmethod
    def get(ma_du_an: str) -> DuAnResponse:
        item = db.session.query(DuAn).get(ma_du_an)
        if not item:
            raise HTTPException(status_code=404, detail="Không tìm thấy dự án")
        return DuAnResponse(
            ma_du_an=item.ma_du_an,
            ten_du_an=item.ten_du_an,
            ma_loai_du_an=item.ma_loai_du_an,
            ma_nhan_vien=item.ma_nhan_vien,
            ma_phong_ban=item.ma_phong_ban,
            ngay_bat_dau_du_kien=item.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=item.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=item.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=item.ngay_ket_thuc_thuc_te,
        )

    @staticmethod
    def create(data: DuAnCreateRequest) -> DuAnResponse:
        if not db.session.query(LoaiDuAn).get(data.ma_loai_du_an):
            raise HTTPException(status_code=404, detail="MA_LOAI_DU_AN không tồn tại")
        if not db.session.query(NhanVien).get(data.ma_nhan_vien):
            raise HTTPException(status_code=404, detail="MA_NHAN_VIEN không tồn tại")
        if not db.session.query(PhongBan).get(data.ma_phong_ban):
            raise HTTPException(status_code=404, detail="MA_PHONG_BAN không tồn tại")
        exist = db.session.query(DuAn).get(data.ma_du_an)
        if exist:
            raise HTTPException(status_code=409, detail="Mã dự án đã tồn tại")
        entity = DuAn(**data.model_dump())
        db.session.add(entity)
        db.session.commit()
        return DuAnResponse(
            ma_du_an=entity.ma_du_an,
            ten_du_an=entity.ten_du_an,
            ma_loai_du_an=entity.ma_loai_du_an,
            ma_nhan_vien=entity.ma_nhan_vien,
            ma_phong_ban=entity.ma_phong_ban,
            ngay_bat_dau_du_kien=entity.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=entity.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=entity.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=entity.ngay_ket_thuc_thuc_te,
        )

    @staticmethod
    def update(ma_du_an: str, data: DuAnUpdateRequest) -> DuAnResponse:
        entity = db.session.query(DuAn).get(ma_du_an)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy dự án")
        payload = data.model_dump(exclude_unset=True)
        if "ma_loai_du_an" in payload and payload["ma_loai_du_an"] is not None:
            if not db.session.query(LoaiDuAn).get(payload["ma_loai_du_an"]):
                raise HTTPException(status_code=404, detail="MA_LOAI_DU_AN không tồn tại")
        if "ma_nhan_vien" in payload and payload["ma_nhan_vien"] is not None:
            if not db.session.query(NhanVien).get(payload["ma_nhan_vien"]):
                raise HTTPException(status_code=404, detail="MA_NHAN_VIEN không tồn tại")
        if "ma_phong_ban" in payload and payload["ma_phong_ban"] is not None:
            if not db.session.query(PhongBan).get(payload["ma_phong_ban"]):
                raise HTTPException(status_code=404, detail="MA_PHONG_BAN không tồn tại")
        for field, value in payload.items():
            setattr(entity, field, value)
        db.session.commit()
        return DuAnResponse(
            ma_du_an=entity.ma_du_an,
            ten_du_an=entity.ten_du_an,
            ma_loai_du_an=entity.ma_loai_du_an,
            ma_nhan_vien=entity.ma_nhan_vien,
            ma_phong_ban=entity.ma_phong_ban,
            ngay_bat_dau_du_kien=entity.ngay_bat_dau_du_kien,
            ngay_ket_thuc_du_kien=entity.ngay_ket_thuc_du_kien,
            ngay_bat_dau_thuc_te=entity.ngay_bat_dau_thuc_te,
            ngay_ket_thuc_thuc_te=entity.ngay_ket_thuc_thuc_te,
        )

    @staticmethod
    def delete(ma_du_an: str) -> bool:
        entity = db.session.query(DuAn).get(ma_du_an)
        if not entity:
            raise HTTPException(status_code=404, detail="Không tìm thấy dự án")
        db.session.delete(entity)
        db.session.commit()
        return True


