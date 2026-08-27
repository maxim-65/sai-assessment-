from datetime import datetime
from pydantic import BaseModel, ConfigDict


class EntityOut(BaseModel):
    id: int
    name: str
    status: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class UserOut(EntityOut):
    email: str
    role_id: int | None = None
    customer_id: int | None = None


class LoginIn(BaseModel):
    email: str
    password: str = ""


class EntityIn(BaseModel):
    name: str
    status: str = "active"
