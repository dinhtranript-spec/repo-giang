from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_cong_viec_nhan_vien import (
    CongViecNhanVienCreateRequest,
    CongViecNhanVienUpdateRequest,
    CongViecNhanVienResponse,
)
from app.schemas.sche_response import DataResponse, BaseResponse
from app.services.srv_cong_viec_nhan_vien import CongViecNhanVienService


router = APIRouter(prefix=f"/cong-viec-nhan-vien")


@router.get("", response_model=DataResponse[List[CongViecNhanVienResponse]])
def list_items(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: CongViecNhanVienService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get(
    "/{ma_nhan_vien}/{ma_cong_viec}", response_model=DataResponse[CongViecNhanVienResponse]
)
def get_item(ma_nhan_vien: str, ma_cong_viec: str, service: CongViecNhanVienService = Depends()):
    data = service.get(ma_nhan_vien, ma_cong_viec)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[CongViecNhanVienResponse])
def create_item(
    body: CongViecNhanVienCreateRequest, service: CongViecNhanVienService = Depends()
):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put(
    "/{ma_nhan_vien}/{ma_cong_viec}", response_model=DataResponse[CongViecNhanVienResponse]
)
def update_item(
    ma_nhan_vien: str,
    ma_cong_viec: str,
    body: CongViecNhanVienUpdateRequest,
    service: CongViecNhanVienService = Depends(),
):
    data = service.update(ma_nhan_vien, ma_cong_viec, body)
    return DataResponse(http_code=200, data=data)


@router.delete(
    "/{ma_nhan_vien}/{ma_cong_viec}", response_model=BaseResponse
)
def delete_item(ma_nhan_vien: str, ma_cong_viec: str, service: CongViecNhanVienService = Depends()):
    service.delete(ma_nhan_vien, ma_cong_viec)
    return BaseResponse(http_code=200, message="Deleted")


