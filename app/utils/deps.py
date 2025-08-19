from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from app.utils.jwt import decode_access_token
from app.models.auth_model import UserDocument
from bson import ObjectId
from fastapi.openapi.utils import get_openapi
from fastapi import FastAPI

# FastAPI built-in scheme: reads "Authorization: Bearer <token>"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/login")  # docs hint; actual login is JSON body basically ismein yeh hoga keh oauth2passwordbearer aik security hy fastapi ko jo header sy token read krleta hy 

async def get_current_user(token: str = Depends(oauth2_scheme)):
    # print("DEBUG RAW TOKEN:", token) # Debugging klye
    payload = decode_access_token(token)
    # print("DEBUG PAYLOAD:", payload) # Debugging klye
    if not payload or "sub" not in payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token or expired token"
        )
    
    user_id = payload["sub"]
    user = UserDocument.objects(id=user_id).exclude('password').first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token or expired token"
        )
    # Normalize 
    return {
        "id": str(user.id),
        "name": user.name,
        "email": user.email
    }


# ✅ Custom OpenAPI for Swagger (Bearer token only)
def custom_openapi(app: FastAPI):
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )
    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }
    for path in openapi_schema["paths"].values():
        for method in path.values():
            method.setdefault("security", []).append({"BearerAuth": []})
    app.openapi_schema = openapi_schema
    return app.openapi_schema
