from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from decimal import Decimal


class UserCreate(BaseModel):
    email: str
    name: Optional[str] = None


class User(BaseModel):
    id: int
    email: str
    name: Optional[str] = None

    class Config:
        from_attributes = True


class AccrualCreate(BaseModel):
    id_accrual: str
    accrual_date: datetime
    service_group: Optional[str] = None
    accrual_type: Optional[str] = None
    article: Optional[str] = None
    sku: Optional[str] = None
    product_name: Optional[str] = None
    quantity: Optional[int] = None
    seller_price: Optional[float] = None
    order_received_date: Optional[datetime] = None
    sales_platform: Optional[str] = None
    work_scheme: Optional[str] = None
    ozon_fee_pct: Optional[float] = None
    localization_index_pct: Optional[float] = None
    avg_delivery_hours: Optional[float] = None
    total_amount_rub: Decimal


class Accrual(AccrualCreate):
    id: int

    class Config:
        from_attributes = True


class AccrualUpdate(BaseModel):
    id_accrual: Optional[str] = None
    accrual_date: Optional[datetime] = None
    service_group: Optional[str] = None
    accrual_type: Optional[str] = None
    article: Optional[str] = None
    sku: Optional[str] = None
    product_name: Optional[str] = None
    quantity: Optional[int] = None
    seller_price: Optional[float] = None
    order_received_date: Optional[datetime] = None
    sales_platform: Optional[str] = None
    work_scheme: Optional[str] = None
    ozon_fee_pct: Optional[float] = None
    localization_index_pct: Optional[float] = None
    avg_delivery_hours: Optional[float] = None
    total_amount_rub: Optional[Decimal] = None


class AccrualStats(BaseModel):
    total_count: int
    total_amount: Decimal
    avg_amount: float
    min_amount: Decimal
    max_amount: Decimal
    by_platform: Optional[dict] = None
    by_service_group: Optional[dict] = None

