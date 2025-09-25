from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_luong import LuongCreateRequest, LuongUpdateRequest, LuongResponse
from app.schemas.sche_response import DataResponse, BaseResponse
from app.services.srv_luong import LuongService


router = APIRouter(prefix=f"/luong")


@router.get("", response_model=DataResponse[List[LuongResponse]])
def list_items(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: LuongService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get(
    "/{ma_nhan_vien}/{ma_bac_luong}", response_model=DataResponse[LuongResponse]
)
def get_item(ma_nhan_vien: str, ma_bac_luong: str, service: LuongService = Depends()):
    data = service.get(ma_nhan_vien, ma_bac_luong)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[LuongResponse])
def create_item(body: LuongCreateRequest, service: LuongService = Depends()):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put(
    "/{ma_nhan_vien}/{ma_bac_luong}", response_model=DataResponse[LuongResponse]
)
def update_item(
    ma_nhan_vien: str,
    ma_bac_luong: str,
    body: LuongUpdateRequest,
    service: LuongService = Depends(),
):
    data = service.update(ma_nhan_vien, ma_bac_luong, body)
    return DataResponse(http_code=200, data=data)


@router.delete(
    "/{ma_nhan_vien}/{ma_bac_luong}", response_model=BaseResponse
)
def delete_item(ma_nhan_vien: str, ma_bac_luong: str, service: LuongService = Depends()):
    service.delete(ma_nhan_vien, ma_bac_luong)
    return BaseResponse(http_code=200, message="Deleted")


