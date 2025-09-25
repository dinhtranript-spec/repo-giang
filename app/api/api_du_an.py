from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_du_an import DuAnCreateRequest, DuAnUpdateRequest, DuAnResponse
from app.schemas.sche_response import DataResponse, BaseResponse
from app.services.srv_du_an import DuAnService


router = APIRouter(prefix=f"/du-an")


@router.get("", response_model=DataResponse[List[DuAnResponse]])
def list_items(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: DuAnService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get("/{ma_du_an}", response_model=DataResponse[DuAnResponse])
def get_item(ma_du_an: str, service: DuAnService = Depends()):
    data = service.get(ma_du_an)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[DuAnResponse])
def create_item(body: DuAnCreateRequest, service: DuAnService = Depends()):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put("/{ma_du_an}", response_model=DataResponse[DuAnResponse])
def update_item(
    ma_du_an: str,
    body: DuAnUpdateRequest,
    service: DuAnService = Depends(),
):
    data = service.update(ma_du_an, body)
    return DataResponse(http_code=200, data=data)


@router.delete("/{ma_du_an}", response_model=BaseResponse)
def delete_item(ma_du_an: str, service: DuAnService = Depends()):
    service.delete(ma_du_an)
    return BaseResponse(http_code=200, message="Deleted")


