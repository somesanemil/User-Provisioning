from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
import enum

# Enums
class CompanyTypeEnum(str, enum.Enum):
    CUSTOMER = "CUSTOMER"
    SIMPLI = "SIMPLI"
    PARTNER = "PARTNER"
    CUSTOMERS_CLIENT = "CUSTOMERS_CLIENT"

class UserTypeEnum(str, enum.Enum):
    EMPLOYEE = "EMPLOYEE"
    CUSTOMER = "CUSTOMER"

class DocumentTypeEnum(str, enum.Enum):
    POLICY = "policy"
    KYC = "kyc"
    FACTFIND = "factfind"

# Models
class Company(Base):
    __tablename__ = "companies"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    max_users = Column(Integer, nullable=False)
    company_type = Column(Enum(CompanyTypeEnum), default=CompanyTypeEnum.CUSTOMER)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    users = relationship("User", back_populates="company")
    domains = relationship("CompanyDomain", back_populates="company")
    subscriptions = relationship("CompanySubscription", back_populates="company")
    usage = relationship("CompanyUsage", back_populates="company")

class CompanyDomain(Base):
    __tablename__ = "company_domains"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("demo.companies.id", ondelete="CASCADE"))
    domain = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    company = relationship("Company", back_populates="domains")

class User(Base):
    __tablename__ = "users"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False)
    fname = Column(String(100))
    lname = Column(String(100))
    username = Column(String(100), unique=True)
    company_id = Column(Integer, ForeignKey("demo.companies.id", ondelete="CASCADE"))
    is_active = Column(Boolean, default=True)
    expiry_date = Column(Date, nullable=True)
    user_type = Column(Enum(UserTypeEnum), default=UserTypeEnum.EMPLOYEE)
    customer_reference = Column(String(100), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    company = relationship("Company", back_populates="users")
    roles = relationship("UserRole", back_populates="user")
    application_access = relationship("UserApplicationAccess", back_populates="user", foreign_keys="UserApplicationAccess.user_id")
    usage = relationship("UserUsage", back_populates="user")
    granted_access = relationship("UserApplicationAccess", foreign_keys="UserApplicationAccess.granted_by", overlaps="application_access")

class CustomerAssignment(Base):
    __tablename__ = "customer_assignments"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    customer_user_id = Column(Integer, ForeignKey("demo.users.id", ondelete="CASCADE"))
    broker_user_id = Column(Integer, ForeignKey("demo.users.id", ondelete="CASCADE"))
    assignment_type = Column(String(50), default="PRIMARY")
    assigned_date = Column(DateTime(timezone=True), server_default=func.now())
    assigned_by = Column(Integer, ForeignKey("demo.users.id", ondelete="SET NULL"))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Role(Base):
    __tablename__ = "roles"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    role_name = Column(String(100), unique=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    user_roles = relationship("UserRole", back_populates="role")

class UserRole(Base):
    __tablename__ = "user_roles"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("demo.users.id", ondelete="CASCADE"))
    role_id = Column(Integer, ForeignKey("demo.roles.id", ondelete="CASCADE"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    user = relationship("User", back_populates="roles")
    role = relationship("Role", back_populates="user_roles")

class Application(Base):
    __tablename__ = "applications"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)
    code = Column(String(50), unique=True, nullable=False)
    description = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    subscriptions = relationship("CompanySubscription", back_populates="application")
    user_access = relationship("UserApplicationAccess", back_populates="application")

class CompanySubscription(Base):
    __tablename__ = "company_subscriptions"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("demo.companies.id", ondelete="CASCADE"))
    application_id = Column(Integer, ForeignKey("demo.applications.id", ondelete="CASCADE"))
    subscription_start_date = Column(DateTime(timezone=True), nullable=False)
    subscription_end_date = Column(DateTime(timezone=True), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    company = relationship("Company", back_populates="subscriptions")
    application = relationship("Application", back_populates="subscriptions")
    user_access = relationship("UserApplicationAccess", back_populates="subscription")

class UserApplicationAccess(Base):
    __tablename__ = "user_application_access"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("demo.users.id", ondelete="CASCADE"))
    application_id = Column(Integer, ForeignKey("demo.applications.id", ondelete="CASCADE"))
    company_subscription_id = Column(Integer, ForeignKey("demo.company_subscriptions.id", ondelete="CASCADE"))
    granted_by = Column(Integer, ForeignKey("demo.users.id"), nullable=True)
    granted_at = Column(DateTime(timezone=True), server_default=func.now())
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    user = relationship("User", back_populates="application_access", foreign_keys=[user_id])
    application = relationship("Application", back_populates="user_access")
    subscription = relationship("CompanySubscription", back_populates="user_access")
    granted_by_user = relationship("User", foreign_keys=[granted_by], overlaps="granted_access")

class UserUsage(Base):
    __tablename__ = "user_usage"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("demo.users.id", ondelete="CASCADE"))
    used_credits = Column(Integer, default=0)
    total_credits = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    user = relationship("User", back_populates="usage")
    details = relationship("UserUsageDetail", back_populates="usage")

class UserUsageDetail(Base):
    __tablename__ = "user_usage_details"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    user_usage_id = Column(Integer, ForeignKey("demo.user_usage.id", ondelete="CASCADE"))
    session_id = Column(String, nullable=False)
    message_id = Column(String, nullable=False)
    used_credits = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    usage = relationship("UserUsage", back_populates="details")

class CompanyUsage(Base):
    __tablename__ = "company_usage"
    __table_args__ = {"schema": "demo"}

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("demo.companies.id", ondelete="CASCADE"))
    used_credits = Column(Integer, default=0)
    total_credits = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    company = relationship("Company", back_populates="usage") 