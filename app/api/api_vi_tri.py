from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_vi_tri import ViTriCreateRequest, ViTriUpdateRequest, ViTriResponse
from app.schemas.sche_response import DataResponse, BaseResponse
from app.services.srv_vi_tri import ViTriService


router = APIRouter(prefix=f"/vi-tri")


@router.get("", response_model=DataResponse[List[ViTriResponse]])
def list_items(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: ViTriService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get("/{ma_vi_tri}", response_model=DataResponse[ViTriResponse])
def get_item(ma_vi_tri: str, service: ViTriService = Depends()):
    data = service.get(ma_vi_tri)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[ViTriResponse])
def create_item(body: ViTriCreateRequest, service: ViTriService = Depends()):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put("/{ma_vi_tri}", response_model=DataResponse[ViTriResponse])
def update_item(
    ma_vi_tri: str,
    body: ViTriUpdateRequest,
    service: ViTriService = Depends(),
):
    data = service.update(ma_vi_tri, body)
    return DataResponse(http_code=200, data=data)


@router.delete("/{ma_vi_tri}", response_model=BaseResponse)
def delete_item(ma_vi_tri: str, service: ViTriService = Depends()):
    service.delete(ma_vi_tri)
    return BaseResponse(http_code=200, message="Deleted")


