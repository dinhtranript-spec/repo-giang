from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_nhan_vien import (
    NhanVienCreateRequest,
    NhanVienUpdateRequest,
    NhanVienResponse,
)
from app.schemas.sche_response import DataResponse, BaseResponse
from app.services.srv_nhan_vien import NhanVienService


router = APIRouter(prefix=f"/nhan-vien")


@router.get("", response_model=DataResponse[List[NhanVienResponse]])
def list_items(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: NhanVienService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get("/{ma_nhan_vien}", response_model=DataResponse[NhanVienResponse])
def get_item(ma_nhan_vien: str, service: NhanVienService = Depends()):
    data = service.get(ma_nhan_vien)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[NhanVienResponse])
def create_item(body: NhanVienCreateRequest, service: NhanVienService = Depends()):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put("/{ma_nhan_vien}", response_model=DataResponse[NhanVienResponse])
def update_item(
    ma_nhan_vien: str,
    body: NhanVienUpdateRequest,
    service: NhanVienService = Depends(),
):
    data = service.update(ma_nhan_vien, body)
    return DataResponse(http_code=200, data=data)


@router.delete("/{ma_nhan_vien}", response_model=BaseResponse)
def delete_item(ma_nhan_vien: str, service: NhanVienService = Depends()):
    service.delete(ma_nhan_vien)
    return BaseResponse(http_code=200, message="Deleted")


