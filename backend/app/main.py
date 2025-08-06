from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import time
from sqlalchemy import text

from app.core.config import settings
from app.core.database import engine, get_db
from app.models import models
from app.api.v1.api import api_router

# Create database tables
models.Base.metadata.create_all(bind=engine)

# Auto-seed data on startup if database is empty
def auto_seed_data():
    """Automatically seed data if the database is empty"""
    from sqlalchemy.orm import sessionmaker
    from datetime import datetime, timedelta
    
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        # Check if data already exists
        companies_count = db.query(models.Company).count()
        roles_count = db.query(models.Role).count()
        applications_count = db.query(models.Application).count()
        
        # Only seed if no data exists
        if companies_count == 0 and roles_count == 0 and applications_count == 0:
            print("Database is empty. Auto-seeding data...")
            
            # Import crud and schemas
            from app.crud import crud
            from app.schemas import schemas
            
            # Seed companies
            companies = [
                {"name": "Demo Company 1", "max_users": 50, "company_type": models.CompanyTypeEnum.CUSTOMER},
                {"name": "Demo Company 2", "max_users": 100, "company_type": models.CompanyTypeEnum.PARTNER},
                {"name": "Simpli Internal", "max_users": 200, "company_type": models.CompanyTypeEnum.SIMPLI},
            ]
            
            created_companies = []
            for company_data in companies:
                company = schemas.CompanyCreate(**company_data)
                db_company = crud.create_company(db, company)
                created_companies.append(db_company)
            
            # Seed roles
            roles = [
                {"role_name": "Admin"},
                {"role_name": "User"},
                {"role_name": "Manager"},
                {"role_name": "Viewer"},
            ]
            
            created_roles = []
            for role_data in roles:
                role = schemas.RoleCreate(**role_data)
                db_role = crud.create_role(db, role)
                created_roles.append(db_role)
            
            # Seed applications
            applications = [
                {"name": "PolicyAgent", "code": "PA", "description": "Policy management application"},
                {"name": "KnowledgeAgent", "code": "KA", "description": "Knowledge base application"},
                {"name": "CustomerPortal", "code": "CP", "description": "Customer portal application"},
            ]
            
            created_apps = []
            for app_data in applications:
                app = schemas.ApplicationCreate(**app_data)
                db_app = crud.create_application(db, app)
                created_apps.append(db_app)
            
            # Create subscriptions for all companies to all applications
            created_subscriptions = []
            for company in created_companies:
                for app in created_apps:
                    start_date = datetime.utcnow()
                    end_date = start_date + timedelta(days=365)
                    
                    subscription = crud.create_company_subscription(
                        db, 
                        company_id=company.id, 
                        app_id=app.id, 
                        start_date=start_date, 
                        end_date=end_date
                    )
                    created_subscriptions.append(subscription)
            
            print(f"Auto-seeding completed: {len(created_companies)} companies, {len(created_roles)} roles, {len(created_apps)} applications, {len(created_subscriptions)} subscriptions")
        else:
            print("Database already contains data. Skipping auto-seeding.")
            
    except Exception as e:
        print(f"Error during auto-seeding: {e}")
    finally:
        db.close()

# Run auto-seeding
auto_seed_data()

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="FastAPI backend for user provisioning with company, role, and application management",
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": settings.PROJECT_NAME, "version": settings.VERSION}

@app.get("/health")
def health_check():
    """
    Comprehensive health check endpoint that verifies:
    - Application status
    - Database connectivity
    - Basic system information
    """
    health_status = {
        "status": "healthy",
        "timestamp": time.time(),
        "version": settings.VERSION,
        "service": settings.PROJECT_NAME,
        "checks": {
            "database": "unknown",
            "application": "healthy"
        }
    }
    
    # Check database connectivity
    try:
        db = next(get_db())
        # Test database connection with a simple query
        result = db.execute(text("SELECT 1"))
        result.fetchone()
        db.close()
        health_status["checks"]["database"] = "healthy"
    except Exception as e:
        health_status["checks"]["database"] = "unhealthy"
        health_status["status"] = "degraded"
        health_status["database_error"] = str(e)
    
    # Determine overall status
    if health_status["checks"]["database"] == "unhealthy":
        health_status["status"] = "unhealthy"
    
    return health_status

# Include API router
app.include_router(api_router, prefix=settings.API_V1_STR)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 