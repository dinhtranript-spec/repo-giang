from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_cong_viec import (
    CongViecCreateRequest,
    CongViecUpdateRequest,
    CongViecResponse,
)
from app.schemas.sche_response import DataResponse, BaseResponse
from app.services.srv_cong_viec import CongViecService


router = APIRouter(prefix=f"/cong-viec")


@router.get("", response_model=DataResponse[List[CongViecResponse]])
def list_items(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: CongViecService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get("/{ma_cong_viec}", response_model=DataResponse[CongViecResponse])
def get_item(ma_cong_viec: str, service: CongViecService = Depends()):
    data = service.get(ma_cong_viec)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[CongViecResponse])
def create_item(body: CongViecCreateRequest, service: CongViecService = Depends()):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put("/{ma_cong_viec}", response_model=DataResponse[CongViecResponse])
def update_item(
    ma_cong_viec: str,
    body: CongViecUpdateRequest,
    service: CongViecService = Depends(),
):
    data = service.update(ma_cong_viec, body)
    return DataResponse(http_code=200, data=data)


@router.delete("/{ma_cong_viec}", response_model=BaseResponse)
def delete_item(ma_cong_viec: str, service: CongViecService = Depends()):
    service.delete(ma_cong_viec)
    return BaseResponse(http_code=200, message="Deleted")


