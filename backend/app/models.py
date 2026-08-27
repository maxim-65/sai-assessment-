from datetime import datetime
from sqlalchemy import String, Integer, Float, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column
from .db import Base


class Entity(Base):
    __abstract__ = True
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(160))
    status: Mapped[str] = mapped_column(String(40), default="active")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    def __init_subclass__(cls, **kwargs):
        if not cls.__dict__.get("__abstract__", False):
            # Explicitly provide table names while keeping model declarations compact.
            import re
            cls.__tablename__ = {
                "NCR": "ncr", "CAPA": "capa", "RMA": "rma",
                "WorkOrder": "work_order", "PurchaseOrder": "purchase_order",
                "ProductionLine": "production_line", "ProductionMetric": "production_metric",
                "InventoryItem": "inventory_item", "RepairCase": "repair_case",
                "ActivityLog": "activity_log",
            }.get(cls.__name__, re.sub(r"(?<!^)(?=[A-Z])", "_", cls.__name__).lower())
        super().__init_subclass__(**kwargs)


class Role(Entity): pass
class Customer(Entity): pass
class Site(Entity):
    customer_id: Mapped[int | None] = mapped_column(ForeignKey("customer.id"), nullable=True)
    location: Mapped[str] = mapped_column(String(160), default="")
class Program(Entity):
    customer_id: Mapped[int | None] = mapped_column(ForeignKey("customer.id"), nullable=True)
    owner: Mapped[str] = mapped_column(String(120), default="")
class Project(Entity):
    program_id: Mapped[int | None] = mapped_column(ForeignKey("program.id"), nullable=True)
    customer_id: Mapped[int | None] = mapped_column(ForeignKey("customer.id"), nullable=True)
    progress: Mapped[float] = mapped_column(Float, default=0)
class Milestone(Entity):
    project_id: Mapped[int | None] = mapped_column(ForeignKey("project.id"), nullable=True)
    due_date: Mapped[str] = mapped_column(String(30), default="")
class WorkOrder(Entity):
    project_id: Mapped[int | None] = mapped_column(ForeignKey("project.id"), nullable=True)
    quantity: Mapped[int] = mapped_column(Integer, default=0)
class Operation(Entity):
    work_order_id: Mapped[int | None] = mapped_column(ForeignKey("work_order.id"), nullable=True)
    sequence: Mapped[int] = mapped_column(Integer, default=1)
class ProductionLine(Entity): pass
class ProductionMetric(Entity):
    production_line_id: Mapped[int | None] = mapped_column(ForeignKey("production_line.id"), nullable=True)
    value: Mapped[float] = mapped_column(Float, default=0)
    metric_type: Mapped[str] = mapped_column(String(60), default="OEE")
class NCR(Entity):
    project_id: Mapped[int | None] = mapped_column(ForeignKey("project.id"), nullable=True)
    severity: Mapped[str] = mapped_column(String(30), default="medium")
class CAPA(Entity):
    ncr_id: Mapped[int | None] = mapped_column(ForeignKey("ncr.id"), nullable=True)
    owner: Mapped[str] = mapped_column(String(120), default="")
class Supplier(Entity): pass
class PurchaseOrder(Entity):
    supplier_id: Mapped[int | None] = mapped_column(ForeignKey("supplier.id"), nullable=True)
    total: Mapped[float] = mapped_column(Float, default=0)
class InventoryItem(Entity):
    quantity: Mapped[int] = mapped_column(Integer, default=0)
    reorder_level: Mapped[int] = mapped_column(Integer, default=0)
class Shipment(Entity):
    purchase_order_id: Mapped[int | None] = mapped_column(ForeignKey("purchase_order.id"), nullable=True)
    tracking: Mapped[str] = mapped_column(String(120), default="")
class RMA(Entity):
    customer_id: Mapped[int | None] = mapped_column(ForeignKey("customer.id"), nullable=True)
    reason: Mapped[str] = mapped_column(Text, default="")
class RepairCase(Entity):
    rma_id: Mapped[int | None] = mapped_column(ForeignKey("rma.id"), nullable=True)
    resolution: Mapped[str] = mapped_column(Text, default="")
class Document(Entity):
    customer_id: Mapped[int | None] = mapped_column(ForeignKey("customer.id"), nullable=True)
    url: Mapped[str] = mapped_column(String(500), default="")
    document_type: Mapped[str] = mapped_column(String(60), default="general")
class Notification(Entity):
    user_id: Mapped[int | None] = mapped_column(ForeignKey("user.id"), nullable=True)
    message: Mapped[str] = mapped_column(Text, default="")
    read: Mapped[bool] = mapped_column(Boolean, default=False)
class ActivityLog(Entity):
    user_id: Mapped[int | None] = mapped_column(ForeignKey("user.id"), nullable=True)
    action: Mapped[str] = mapped_column(String(160), default="")


class User(Entity):
    email: Mapped[str] = mapped_column(String(200), unique=True)
    role_id: Mapped[int | None] = mapped_column(ForeignKey("role.id"), nullable=True)
    customer_id: Mapped[int | None] = mapped_column(ForeignKey("customer.id"), nullable=True)
