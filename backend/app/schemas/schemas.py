from pydantic import BaseModel, field_validator
from typing import Optional, List
from datetime import datetime, date
from app.models.models import CompanyTypeEnum, UserTypeEnum
import re

# Base schemas
class CompanyBase(BaseModel):
    name: str
    max_users: int
    company_type: CompanyTypeEnum = CompanyTypeEnum.CUSTOMER

class CompanyCreate(CompanyBase):
    pass

class Company(CompanyBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class UserBase(BaseModel):
    email: str
    fname: Optional[str] = None
    lname: Optional[str] = None
    username: Optional[str] = None
    company_id: int
    is_active: bool = True
    expiry_date: Optional[date] = None
    user_type: UserTypeEnum = UserTypeEnum.EMPLOYEE
    customer_reference: Optional[str] = None

    @field_validator('email')
    @classmethod
    def validate_email(cls, v):
        if not re.match(r"[^@]+@[^@]+\.[^@]+", v):
            raise ValueError('Invalid email format')
        return v

class UserCreate(UserBase):
    role_ids: List[int] = []
    application_ids: List[int] = []

class UserUpdate(BaseModel):
    email: Optional[str] = None
    fname: Optional[str] = None
    lname: Optional[str] = None
    username: Optional[str] = None
    company_id: Optional[int] = None
    is_active: Optional[bool] = None
    expiry_date: Optional[date] = None
    user_type: Optional[UserTypeEnum] = None
    customer_reference: Optional[str] = None
    role_ids: Optional[List[int]] = None
    application_ids: Optional[List[int]] = None

    @field_validator('email')
    @classmethod
    def validate_email(cls, v):
        if v is not None and not re.match(r"[^@]+@[^@]+\.[^@]+", v):
            raise ValueError('Invalid email format')
        return v

class User(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class RoleBase(BaseModel):
    role_name: str

class RoleCreate(RoleBase):
    pass

class Role(RoleBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class ApplicationBase(BaseModel):
    name: str
    code: str
    description: Optional[str] = None
    is_active: bool = True

class ApplicationCreate(ApplicationBase):
    pass

class Application(ApplicationBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class UserRoleBase(BaseModel):
    user_id: int
    role_id: int

class UserRole(UserRoleBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class UserApplicationAccessBase(BaseModel):
    user_id: int
    application_id: int
    company_subscription_id: int
    granted_by: Optional[int] = None
    is_active: bool = True

class UserApplicationAccess(UserApplicationAccessBase):
    id: int
    granted_at: datetime
    created_at: datetime

    class Config:
        from_attributes = True

# Response schemas with relationships
class UserRoleResponse(BaseModel):
    id: int
    role_name: str
    created_at: datetime

    class Config:
        from_attributes = True

class UserApplicationResponse(BaseModel):
    id: int
    application_id: int
    application_name: str
    application_code: str
    granted_at: datetime
    is_active: bool

    class Config:
        from_attributes = True

class UserWithDetails(User):
    company: Optional[Company] = None
    roles: List[UserRoleResponse] = []
    application_access: List[UserApplicationResponse] = []

    class Config:
        from_attributes = True

class CompanyWithDetails(Company):
    users: List[User] = []
    domains: List[dict] = []
    subscriptions: List[dict] = []

    class Config:
        from_attributes = True

# API Response schemas
class UserProvisionResponse(BaseModel):
    user: UserWithDetails
    message: str
    success: bool = True

class UserModifyResponse(BaseModel):
    user: UserWithDetails
    message: str
    success: bool = True

class UserDeleteResponse(BaseModel):
    message: str
    success: bool = True

class ErrorResponse(BaseModel):
    detail: str
    success: bool = False 