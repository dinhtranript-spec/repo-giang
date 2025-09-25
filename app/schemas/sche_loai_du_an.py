from pydantic import BaseModel, Field


class LoaiDuAnCreateRequest(BaseModel):
    ma_loai_du_an: str = Field(max_length=5)
    ten_loai_du_an: str = Field(max_length=5)
    so_luong_nguoi_toi_da: str = Field(max_length=5)


class LoaiDuAnUpdateRequest(BaseModel):
    ten_loai_du_an: str | None = Field(default=None, max_length=5)
    so_luong_nguoi_toi_da: str | None = Field(default=None, max_length=5)


class LoaiDuAnResponse(BaseModel):
    ma_loai_du_an: str
    ten_loai_du_an: str
    so_luong_nguoi_toi_da: str


