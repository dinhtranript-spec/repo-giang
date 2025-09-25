from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_bac_luong import (
    BacLuongCreateRequest,
    BacLuongUpdateRequest,
    BacLuongResponse,
)
from app.schemas.sche_response import DataResponse, BaseResponse, MetadataResponse
from app.services.srv_bac_luong import BacLuongService


router = APIRouter(prefix=f"/bac-luong")


@router.get("", response_model=DataResponse[List[BacLuongResponse]])
def list_bac_luong(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: BacLuongService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get("/{ma_bac_luong}", response_model=DataResponse[BacLuongResponse])
def get_bac_luong(ma_bac_luong: str, service: BacLuongService = Depends()):
    data = service.get(ma_bac_luong)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[BacLuongResponse])
def create_bac_luong(
    body: BacLuongCreateRequest, service: BacLuongService = Depends()
):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put("/{ma_bac_luong}", response_model=DataResponse[BacLuongResponse])
def update_bac_luong(
    ma_bac_luong: str, body: BacLuongUpdateRequest, service: BacLuongService = Depends()
):
    data = service.update(ma_bac_luong, body)
    return DataResponse(http_code=200, data=data)


@router.delete("/{ma_bac_luong}", response_model=BaseResponse)
def delete_bac_luong(ma_bac_luong: str, service: BacLuongService = Depends()):
    service.delete(ma_bac_luong)
    return BaseResponse(http_code=200, message="Deleted")


