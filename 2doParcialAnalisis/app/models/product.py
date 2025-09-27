from sqlalchemy import CheckConstraint, Column, Integer, String, Numeric, Boolean, Enum, DateTime, func, UniqueConstraint
from sqlalchemy.orm import declarative_base
import enum

Base = declarative_base()

class CategoriaEnum(str, enum.Enum):
    Pan = "Pan"
    Pastelería = "Pastelería"
    Bebidas = "Bebidas"
    Otros = "Otros"

class Product(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(150), nullable=False)
    sku = Column(String(50), nullable=False, unique=True, index=True)
    categoria = Column(Enum(CategoriaEnum, name="categoria_enum"), nullable=False)
    precio_unitario = Column(Numeric(10, 2), nullable=False)
    stock = Column(Integer, nullable=False, default=0)
    disponible = Column(Boolean, nullable=False, default=True)
    fecha_registro = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    fecha_actualizacion = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    __table_args__ = (
        UniqueConstraint("sku", name="uq_product_sku"),
        CheckConstraint("precio_unitario > 0", name="ck_precio_positivo"),
        CheckConstraint("stock >= 0", name="ck_stock_no_negativo"),
    )
