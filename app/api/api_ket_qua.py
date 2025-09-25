from typing import List

from fastapi import APIRouter, Depends

from app.schemas.sche_base import PaginationParams, SortParams
from app.schemas.sche_ket_qua import KetQuaCreateRequest, KetQuaUpdateRequest, KetQuaResponse
from app.schemas.sche_response import DataResponse, BaseResponse
from app.services.srv_ket_qua import KetQuaService


router = APIRouter(prefix=f"/ket-qua")


@router.get("", response_model=DataResponse[List[KetQuaResponse]])
def list_items(
    pagination: PaginationParams = Depends(),
    sort: SortParams = Depends(),
    service: KetQuaService = Depends(),
):
    data, metadata = service.list(pagination, sort)
    return DataResponse(http_code=200, data=data, metadata=metadata)


@router.get("/{ma_ket_qua}", response_model=DataResponse[KetQuaResponse])
def get_item(ma_ket_qua: str, service: KetQuaService = Depends()):
    data = service.get(ma_ket_qua)
    return DataResponse(http_code=200, data=data)


@router.post("", response_model=DataResponse[KetQuaResponse])
def create_item(body: KetQuaCreateRequest, service: KetQuaService = Depends()):
    data = service.create(body)
    return DataResponse(http_code=201, data=data)


@router.put("/{ma_ket_qua}", response_model=DataResponse[KetQuaResponse])
def update_item(
    ma_ket_qua: str,
    body: KetQuaUpdateRequest,
    service: KetQuaService = Depends(),
):
    data = service.update(ma_ket_qua, body)
    return DataResponse(http_code=200, data=data)


@router.delete("/{ma_ket_qua}", response_model=BaseResponse)
def delete_item(ma_ket_qua: str, service: KetQuaService = Depends()):
    service.delete(ma_ket_qua)
    return BaseResponse(http_code=200, message="Deleted")


