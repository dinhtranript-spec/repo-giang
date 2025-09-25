from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_phong_ban import (
    PhongBanCreateRequest,
    PhongBanUpdateRequest,
    PhongBanResponse,
)
from app.schemas.sche_response import DataResponse, BaseResponse
from app.services.srv_phong_ban import PhongBanService


router = APIRouter(prefix=f"/phong-ban")


@router.get("", response_model=DataResponse[List[PhongBanResponse]])
def list_items(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: PhongBanService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get("/{ma_phong_ban}", response_model=DataResponse[PhongBanResponse])
def get_item(ma_phong_ban: str, service: PhongBanService = Depends()):
    data = service.get(ma_phong_ban)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[PhongBanResponse])
def create_item(body: PhongBanCreateRequest, service: PhongBanService = Depends()):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put("/{ma_phong_ban}", response_model=DataResponse[PhongBanResponse])
def update_item(
    ma_phong_ban: str,
    body: PhongBanUpdateRequest,
    service: PhongBanService = Depends(),
):
    data = service.update(ma_phong_ban, body)
    return DataResponse(http_code=200, data=data)


@router.delete("/{ma_phong_ban}", response_model=BaseResponse)
def delete_item(ma_phong_ban: str, service: PhongBanService = Depends()):
    service.delete(ma_phong_ban)
    return BaseResponse(http_code=200, message="Deleted")


