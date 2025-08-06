from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.api.deps import get_db
from app.crud import crud
from app.schemas import schemas
from app.models import models

router = APIRouter()

@router.post("/", response_model=dict)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """
    Create a new user with company, role, and application access.
    """
    try:
        # Validate user provisioning data
        validation_errors = crud.validate_user_provisioning(db, user)
        if validation_errors:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"errors": validation_errors}
            )
        
        # Create user with all related data
        db_user = crud.create_user(db, user)
        
        # Get user with details for response
        user_with_details = crud.get_user_with_details(db, db_user.id)
        
        # Convert to dict format for frontend compatibility
        user_dict = {
            "id": user_with_details.id,
            "email": user_with_details.email,
            "fname": user_with_details.fname,
            "lname": user_with_details.lname,
            "username": user_with_details.username,
            "company_id": user_with_details.company_id,
            "is_active": user_with_details.is_active,
            "expiry_date": user_with_details.expiry_date,
            "user_type": user_with_details.user_type,
            "customer_reference": user_with_details.customer_reference,
            "created_at": user_with_details.created_at,
            "company": {
                "id": user_with_details.company.id,
                "name": user_with_details.company.name,
                "max_users": user_with_details.company.max_users,
                "company_type": user_with_details.company.company_type,
                "created_at": user_with_details.company.created_at
            } if user_with_details.company else None,
            "roles": [{"id": ur.role.id, "role_name": ur.role.role_name, "created_at": ur.role.created_at} for ur in user_with_details.roles] if user_with_details.roles else [],
            "application_access": [{"id": uaa.id, "application_id": uaa.application.id, "application_name": uaa.application.name, "application_code": uaa.application.code, "granted_at": uaa.granted_at, "is_active": uaa.is_active} for uaa in user_with_details.application_access] if user_with_details.application_access else []
        }
        
        return {
            "user": user_dict,
            "message": "User successfully provisioned with company, roles, and application access",
            "success": True
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error provisioning user: {str(e)}"
        )

@router.put("/{user_id}", response_model=dict)
def update_user(user_id: int, user_update: schemas.UserUpdate, db: Session = Depends(get_db)):
    """
    Update an existing user's details including company, role, and application access.
    """
    try:
        # Check if user exists
        existing_user = crud.get_user(db, user_id)
        if not existing_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Update user
        updated_user = crud.update_user(db, user_id, user_update)
        if not updated_user:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to update user"
            )
        
        # Get user with details for response
        user_with_details = crud.get_user_with_details(db, user_id)
        
        # Convert to dict format for frontend compatibility
        user_dict = {
            "id": user_with_details.id,
            "email": user_with_details.email,
            "fname": user_with_details.fname,
            "lname": user_with_details.lname,
            "username": user_with_details.username,
            "company_id": user_with_details.company_id,
            "is_active": user_with_details.is_active,
            "expiry_date": user_with_details.expiry_date,
            "user_type": user_with_details.user_type,
            "customer_reference": user_with_details.customer_reference,
            "created_at": user_with_details.created_at,
            "company": {
                "id": user_with_details.company.id,
                "name": user_with_details.company.name,
                "max_users": user_with_details.company.max_users,
                "company_type": user_with_details.company.company_type,
                "created_at": user_with_details.company.created_at
            } if user_with_details.company else None,
            "roles": [{"id": ur.role.id, "role_name": ur.role.role_name, "created_at": ur.role.created_at} for ur in user_with_details.roles] if user_with_details.roles else [],
            "application_access": [{"id": uaa.id, "application_id": uaa.application.id, "application_name": uaa.application.name, "application_code": uaa.application.code, "granted_at": uaa.granted_at, "is_active": uaa.is_active} for uaa in user_with_details.application_access] if user_with_details.application_access else []
        }
        
        return {
            "user": user_dict,
            "message": "User successfully modified",
            "success": True
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error modifying user: {str(e)}"
        )

@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    """
    Delete a user from the system.
    """
    try:
        # Check if user exists
        existing_user = crud.get_user(db, user_id)
        if not existing_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Delete user (cascade will handle related records)
        success = crud.delete_user(db, user_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to delete user"
            )
        
        return {
            "message": "User successfully deleted",
            "success": True
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting user: {str(e)}"
        )

@router.get("/", response_model=dict)
def get_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all users with pagination and relationships"""
    users = crud.get_users(db, skip=skip, limit=limit)
    total_count = crud.get_users_count(db)
    
    return {
        "users": users,
        "pagination": {
            "skip": skip,
            "limit": limit,
            "total": total_count,
            "page": (skip // limit) + 1,
            "total_pages": (total_count + limit - 1) // limit
        }
    }

@router.get("/{user_id}", response_model=schemas.UserWithDetails)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """Get a specific user with details"""
    user = crud.get_user_with_details(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user 