from typing import Optional
from pydantic import BaseModel, Field


class KetQuaCreateRequest(BaseModel):
    ma_ket_qua: str = Field(max_length=5)
    ket_qua: Optional[str] = Field(default=None, max_length=5)


class KetQuaUpdateRequest(BaseModel):
    ket_qua: Optional[str] = Field(default=None, max_length=5)


class KetQuaResponse(BaseModel):
    ma_ket_qua: str
    ket_qua: Optional[str] = None


