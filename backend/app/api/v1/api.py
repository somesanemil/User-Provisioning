from fastapi import APIRouter

from app.api.v1.endpoints import users, companies, roles, applications

api_router = APIRouter()

api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(companies.router, prefix="/companies", tags=["companies"])
api_router.include_router(roles.router, prefix="/roles", tags=["roles"])
api_router.include_router(applications.router, prefix="/applications", tags=["applications"]) 