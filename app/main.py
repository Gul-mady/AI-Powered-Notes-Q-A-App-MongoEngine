from fastapi import FastAPI
from app.routes import auth_routes, notes_routes
from fastapi.security import OAuth2PasswordBearer
from fastapi.openapi.utils import get_openapi

from app.utils.deps import custom_openapi

app = FastAPI(title="FastAPI + MongoDB CRUD", version="1.0")

app.openapi = lambda: custom_openapi(app)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/api/v1/auth/login")

app.include_router(auth_routes.router)
app.include_router(notes_routes.router)



