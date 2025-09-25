from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_loai_du_an import LoaiDuAnCreateRequest, LoaiDuAnUpdateRequest, LoaiDuAnResponse
from app.schemas.sche_response import DataResponse, BaseResponse
from app.services.srv_loai_du_an import LoaiDuAnService


router = APIRouter(prefix=f"/loai-du-an")


@router.get("", response_model=DataResponse[List[LoaiDuAnResponse]])
def list_items(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: LoaiDuAnService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get("/{ma_loai_du_an}", response_model=DataResponse[LoaiDuAnResponse])
def get_item(ma_loai_du_an: str, service: LoaiDuAnService = Depends()):
    data = service.get(ma_loai_du_an)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[LoaiDuAnResponse])
def create_item(body: LoaiDuAnCreateRequest, service: LoaiDuAnService = Depends()):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put("/{ma_loai_du_an}", response_model=DataResponse[LoaiDuAnResponse])
def update_item(
    ma_loai_du_an: str,
    body: LoaiDuAnUpdateRequest,
    service: LoaiDuAnService = Depends(),
):
    data = service.update(ma_loai_du_an, body)
    return DataResponse(http_code=200, data=data)


@router.delete("/{ma_loai_du_an}", response_model=BaseResponse)
def delete_item(ma_loai_du_an: str, service: LoaiDuAnService = Depends()):
    service.delete(ma_loai_du_an)
    return BaseResponse(http_code=200, message="Deleted")


