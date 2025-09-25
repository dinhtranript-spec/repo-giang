from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_cong_doan import (
    CongDoanCreateRequest,
    CongDoanUpdateRequest,
    CongDoanResponse,
)
from app.schemas.sche_response import DataResponse, BaseResponse
from app.services.srv_cong_doan import CongDoanService


router = APIRouter(prefix=f"/cong-doan")


@router.get("", response_model=DataResponse[List[CongDoanResponse]])
def list_items(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: CongDoanService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get("/{ma_cong_doan}", response_model=DataResponse[CongDoanResponse])
def get_item(ma_cong_doan: str, service: CongDoanService = Depends()):
    data = service.get(ma_cong_doan)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[CongDoanResponse])
def create_item(body: CongDoanCreateRequest, service: CongDoanService = Depends()):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put("/{ma_cong_doan}", response_model=DataResponse[CongDoanResponse])
def update_item(
    ma_cong_doan: str,
    body: CongDoanUpdateRequest,
    service: CongDoanService = Depends(),
):
    data = service.update(ma_cong_doan, body)
    return DataResponse(http_code=200, data=data)


@router.delete("/{ma_cong_doan}", response_model=BaseResponse)
def delete_item(ma_cong_doan: str, service: CongDoanService = Depends()):
    service.delete(ma_cong_doan)
    return BaseResponse(http_code=200, message="Deleted")


