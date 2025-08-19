from pydantic import BaseModel, EmailStr
from mongoengine import Document, StringField, EmailField, DateTimeField
from datetime import datetime, timezone

# MongoEngine Document Model
class UserDocument(Document):
    name = StringField(required=True)
    email = EmailField(required=True, unique=True)
    password = StringField(required=True)
    created_at = DateTimeField(default=datetime.now(timezone.utc))
    
    meta = {
        'collection': 'users',
        'indexes': [
            'email'
        ]
    }

# Pydantic Models for API validation (keeping existing structure)
class User(BaseModel):
    name: str
    email: EmailStr
    password: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"