from sqlalchemy.orm import Session, joinedload
from sqlalchemy import and_, or_
from typing import List, Optional
from datetime import datetime, date
import uuid
from app.models import models
from app.schemas import schemas

# Company CRUD operations
def get_company(db: Session, company_id: int):
    return db.query(models.Company).filter(models.Company.id == company_id).first()

def get_companies(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Company).offset(skip).limit(limit).all()

def create_company(db: Session, company: schemas.CompanyCreate):
    db_company = models.Company(**company.dict())
    db.add(db_company)
    db.commit()
    db.refresh(db_company)
    return db_company

# User CRUD operations
def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    users = db.query(models.User).options(
        joinedload(models.User.company),
        joinedload(models.User.roles).joinedload(models.UserRole.role),
        joinedload(models.User.application_access).joinedload(models.UserApplicationAccess.application)
    ).offset(skip).limit(limit).all()
    
    # Convert to dict format for frontend compatibility
    result = []
    for user in users:
        user_dict = {
            "id": user.id,
            "email": user.email,
            "fname": user.fname,
            "lname": user.lname,
            "username": user.username,
            "company_id": user.company_id,
            "is_active": user.is_active,
            "expiry_date": user.expiry_date,
            "user_type": user.user_type,
            "customer_reference": user.customer_reference,
            "created_at": user.created_at,
            "company": {
                "id": user.company.id,
                "name": user.company.name,
                "max_users": user.company.max_users,
                "company_type": user.company.company_type,
                "created_at": user.company.created_at
            } if user.company else None,
            "roles": [{"id": ur.role.id, "role_name": ur.role.role_name, "created_at": ur.role.created_at} for ur in user.roles] if user.roles else [],
            "application_access": [{"id": uaa.id, "application_id": uaa.application.id, "application_name": uaa.application.name, "application_code": uaa.application.code, "granted_at": uaa.granted_at, "is_active": uaa.is_active} for uaa in user.application_access] if user.application_access else []
        }
        result.append(user_dict)
    
    return result

def get_users_count(db: Session):
    """Get total count of users"""
    return db.query(models.User).count()

def get_users_by_company(db: Session, company_id: int):
    return db.query(models.User).filter(models.User.company_id == company_id).all()

def create_user(db: Session, user: schemas.UserCreate):
    # Generate customer reference if user type is CUSTOMER
    customer_ref = None
    if user.user_type == models.UserTypeEnum.CUSTOMER:
        customer_ref = f"DEMO-CUST-{str(uuid.uuid4())[:8].upper()}"
    
    # Create user
    user_data = user.dict(exclude={'role_ids', 'application_ids'})
    if customer_ref:
        user_data['customer_reference'] = customer_ref
    
    db_user = models.User(**user_data)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    # Assign roles
    if user.role_ids:
        for role_id in user.role_ids:
            user_role = models.UserRole(user_id=db_user.id, role_id=role_id)
            db.add(user_role)
    
    # Assign application access
    if user.application_ids:
        for app_id in user.application_ids:
            # Get company subscription for this application
            subscription = db.query(models.CompanySubscription).filter(
                and_(
                    models.CompanySubscription.company_id == user.company_id,
                    models.CompanySubscription.application_id == app_id,
                    models.CompanySubscription.is_active == True
                )
            ).first()
            
            if subscription:
                user_app_access = models.UserApplicationAccess(
                    user_id=db_user.id,
                    application_id=app_id,
                    company_subscription_id=subscription.id
                )
                db.add(user_app_access)
    
    # Create user usage record
    user_usage = models.UserUsage(user_id=db_user.id)
    db.add(user_usage)
    
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user_update: schemas.UserUpdate):
    db_user = get_user(db, user_id)
    if not db_user:
        return None
    
    # Validate email if it's being updated
    if user_update.email is not None:
        # Email format validation (using the same pattern as in schemas)
        import re
        if not re.match(r"[^@]+@[^@]+\.[^@]+", user_update.email):
            raise ValueError("Invalid email format")
        
        # Email uniqueness validation (exclude current user)
        existing_email = get_user_by_email(db, user_update.email)
        if existing_email and existing_email.id != user_id:
            raise ValueError(f"Email '{user_update.email}' is already in use by another user")
    
    # Validate username if it's being updated
    if user_update.username is not None:
        # Username format validation
        if len(user_update.username) < 3:
            raise ValueError("Username must be at least 3 characters long")
        elif len(user_update.username) > 50:
            raise ValueError("Username must be no more than 50 characters long")
        elif not user_update.username.replace('_', '').replace('-', '').isalnum():
            raise ValueError("Username can only contain letters, numbers, underscores, and hyphens")
        
        # Username uniqueness validation (exclude current user)
        existing_username = get_user_by_username(db, user_update.username)
        if existing_username and existing_username.id != user_id:
            raise ValueError(f"Username '{user_update.username}' is already taken")
    
    # Update user fields
    update_data = user_update.dict(exclude_unset=True, exclude={'role_ids', 'application_ids'})
    for field, value in update_data.items():
        setattr(db_user, field, value)
    
    # Update roles if provided
    if user_update.role_ids is not None:
        # Remove existing roles
        db.query(models.UserRole).filter(models.UserRole.user_id == user_id).delete()
        
        # Add new roles
        for role_id in user_update.role_ids:
            user_role = models.UserRole(user_id=user_id, role_id=role_id)
            db.add(user_role)
    
    # Update application access if provided
    if user_update.application_ids is not None:
        # Remove existing application access
        db.query(models.UserApplicationAccess).filter(
            models.UserApplicationAccess.user_id == user_id
        ).delete()
        
        # Add new application access
        company_id = user_update.company_id or db_user.company_id
        for app_id in user_update.application_ids:
            subscription = db.query(models.CompanySubscription).filter(
                and_(
                    models.CompanySubscription.company_id == company_id,
                    models.CompanySubscription.application_id == app_id,
                    models.CompanySubscription.is_active == True
                )
            ).first()
            
            if subscription:
                user_app_access = models.UserApplicationAccess(
                    user_id=user_id,
                    application_id=app_id,
                    company_subscription_id=subscription.id
                )
                db.add(user_app_access)
    
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int):
    db_user = get_user(db, user_id)
    if not db_user:
        return False
    
    # Delete user (cascade will handle related records)
    db.delete(db_user)
    db.commit()
    return True

# Role CRUD operations
def get_role(db: Session, role_id: int):
    return db.query(models.Role).filter(models.Role.id == role_id).first()

def get_roles(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Role).offset(skip).limit(limit).all()

def create_role(db: Session, role: schemas.RoleCreate):
    db_role = models.Role(**role.dict())
    db.add(db_role)
    db.commit()
    db.refresh(db_role)
    return db_role

# Application CRUD operations
def get_application(db: Session, app_id: int):
    return db.query(models.Application).filter(models.Application.id == app_id).first()

def get_applications(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Application).filter(models.Application.is_active == True).offset(skip).limit(limit).all()

def create_application(db: Session, app: schemas.ApplicationCreate):
    db_app = models.Application(**app.dict())
    db.add(db_app)
    db.commit()
    db.refresh(db_app)
    return db_app

# Company Subscription CRUD operations
def get_company_subscription(db: Session, company_id: int, app_id: int):
    return db.query(models.CompanySubscription).filter(
        and_(
            models.CompanySubscription.company_id == company_id,
            models.CompanySubscription.application_id == app_id,
            models.CompanySubscription.is_active == True
        )
    ).first()

def create_company_subscription(db: Session, company_id: int, app_id: int, start_date: datetime, end_date: Optional[datetime] = None):
    subscription = models.CompanySubscription(
        company_id=company_id,
        application_id=app_id,
        subscription_start_date=start_date,
        subscription_end_date=end_date
    )
    db.add(subscription)
    db.commit()
    db.refresh(subscription)
    return subscription

# Utility functions
def get_user_with_details(db: Session, user_id: int):
    return db.query(models.User).options(
        joinedload(models.User.company),
        joinedload(models.User.roles).joinedload(models.UserRole.role),
        joinedload(models.User.application_access).joinedload(models.UserApplicationAccess.application)
    ).filter(models.User.id == user_id).first()

def validate_user_provisioning(db: Session, user_data: schemas.UserCreate):
    """Validate user provisioning data"""
    errors = []
    
    # Check if company exists
    company = get_company(db, user_data.company_id)
    if not company:
        errors.append(f"Company with ID {user_data.company_id} does not exist")
    
    # Check if email is unique
    existing_user = get_user_by_email(db, user_data.email)
    if existing_user:
        errors.append(f"User with email {user_data.email} already exists")
    
    # Check if username is provided and unique
    if user_data.username:
        # Username format validation
        if len(user_data.username) < 3:
            errors.append("Username must be at least 3 characters long")
        elif len(user_data.username) > 50:
            errors.append("Username must be no more than 50 characters long")
        elif not user_data.username.replace('_', '').replace('-', '').isalnum():
            errors.append("Username can only contain letters, numbers, underscores, and hyphens")
        
        # Username uniqueness validation
        existing_username = get_user_by_username(db, user_data.username)
        if existing_username:
            errors.append(f"Username '{user_data.username}' is already taken")
    
    # Check if roles exist
    for role_id in user_data.role_ids:
        role = get_role(db, role_id)
        if not role:
            errors.append(f"Role with ID {role_id} does not exist")
    
    # Check if applications exist and company has subscriptions
    for app_id in user_data.application_ids:
        app = get_application(db, app_id)
        if not app:
            errors.append(f"Application with ID {app_id} does not exist")
        else:
            subscription = get_company_subscription(db, user_data.company_id, app_id)
            if not subscription:
                errors.append(f"Company {user_data.company_id} does not have subscription for application {app_id}")
    
    return errors 