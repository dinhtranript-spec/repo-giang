from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_phong_ban_nhan_vien import (
    PhongBanNhanVienCreateRequest,
    PhongBanNhanVienUpdateRequest,
    PhongBanNhanVienResponse,
)
from app.schemas.sche_response import DataResponse, BaseResponse
from app.services.srv_phong_ban_nhan_vien import PhongBanNhanVienService


router = APIRouter(prefix=f"/phong-ban-nhan-vien")


@router.get("", response_model=DataResponse[List[PhongBanNhanVienResponse]])
def list_items(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: PhongBanNhanVienService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get(
    "/{ma_vi_tri}/{ma_phong_ban}/{ma_nhan_vien}/{ngay_bat_dau}",
    response_model=DataResponse[PhongBanNhanVienResponse],
)
def get_item(
    ma_vi_tri: str,
    ma_phong_ban: str,
    ma_nhan_vien: str,
    ngay_bat_dau: str,
    service: PhongBanNhanVienService = Depends(),
):
    data = service.get(ma_vi_tri, ma_phong_ban, ma_nhan_vien, ngay_bat_dau)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[PhongBanNhanVienResponse])
def create_item(
    body: PhongBanNhanVienCreateRequest, service: PhongBanNhanVienService = Depends()
):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put(
    "/{ma_vi_tri}/{ma_phong_ban}/{ma_nhan_vien}/{ngay_bat_dau}",
    response_model=DataResponse[PhongBanNhanVienResponse],
)
def update_item(
    ma_vi_tri: str,
    ma_phong_ban: str,
    ma_nhan_vien: str,
    ngay_bat_dau: str,
    body: PhongBanNhanVienUpdateRequest,
    service: PhongBanNhanVienService = Depends(),
):
    data = service.update(ma_vi_tri, ma_phong_ban, ma_nhan_vien, ngay_bat_dau, body)
    return DataResponse(http_code=200, data=data)


@router.delete(
    "/{ma_vi_tri}/{ma_phong_ban}/{ma_nhan_vien}/{ngay_bat_dau}", response_model=BaseResponse
)
def delete_item(
    ma_vi_tri: str,
    ma_phong_ban: str,
    ma_nhan_vien: str,
    ngay_bat_dau: str,
    service: PhongBanNhanVienService = Depends(),
):
    service.delete(ma_vi_tri, ma_phong_ban, ma_nhan_vien, ngay_bat_dau)
    return BaseResponse(http_code=200, message="Deleted")


