from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime
from app.models.product import CategoriaEnum  # ⬅️ usa el Enum real

class ProductBase(BaseModel):
    nombre: str = Field(..., max_length=150)
    sku: str = Field(..., max_length=50)
    categoria: CategoriaEnum                     # ⬅️ Enum, no Literal
    precio_unitario: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)
    disponible: bool = True

    @field_validator("sku")
    @classmethod
    def sku_format(cls, v: str) -> str:
        if "-" not in v or len(v) < 5:
            raise ValueError("SKU inválido. Ejemplo: PAN-0001")
        return v

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    nombre: Optional[str] = Field(None, max_length=150)
    categoria: Optional[CategoriaEnum] = None     # ⬅️ Enum opcional
    precio_unitario: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    disponible: Optional[bool] = None

class ProductOut(ProductBase):
    id: int
    fecha_registro: datetime
    fecha_actualizacion: datetime

    class Config:
        from_attributes = True
