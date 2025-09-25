from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_cong_doan_nhan_vien import (
    CongDoanNhanVienCreateRequest,
    CongDoanNhanVienUpdateRequest,
    CongDoanNhanVienResponse,
)
from app.schemas.sche_response import DataResponse, BaseResponse
from app.services.srv_cong_doan_nhan_vien import CongDoanNhanVienService


router = APIRouter(prefix=f"/cong-doan-nhan-vien")


@router.get("", response_model=DataResponse[List[CongDoanNhanVienResponse]])
def list_items(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: CongDoanNhanVienService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get(
    "/{ma_cong_doan}/{ma_nhan_vien}/{ma_du_an}",
    response_model=DataResponse[CongDoanNhanVienResponse],
)
def get_item(ma_cong_doan: str, ma_nhan_vien: str, ma_du_an: str, service: CongDoanNhanVienService = Depends()):
    data = service.get(ma_cong_doan, ma_nhan_vien, ma_du_an)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[CongDoanNhanVienResponse])
def create_item(
    body: CongDoanNhanVienCreateRequest, service: CongDoanNhanVienService = Depends()
):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put(
    "/{ma_cong_doan}/{ma_nhan_vien}/{ma_du_an}",
    response_model=DataResponse[CongDoanNhanVienResponse],
)
def update_item(
    ma_cong_doan: str,
    ma_nhan_vien: str,
    ma_du_an: str,
    body: CongDoanNhanVienUpdateRequest,
    service: CongDoanNhanVienService = Depends(),
):
    data = service.update(ma_cong_doan, ma_nhan_vien, ma_du_an, body)
    return DataResponse(http_code=200, data=data)


@router.delete(
    "/{ma_cong_doan}/{ma_nhan_vien}/{ma_du_an}", response_model=BaseResponse
)
def delete_item(ma_cong_doan: str, ma_nhan_vien: str, ma_du_an: str, service: CongDoanNhanVienService = Depends()):
    service.delete(ma_cong_doan, ma_nhan_vien, ma_du_an)
    return BaseResponse(http_code=200, message="Deleted")


