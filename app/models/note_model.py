from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from mongoengine import Document, StringField, ListField, ReferenceField, DateTimeField, ObjectIdField


# MongoEngine Document Model
class Note(Document):
    title = StringField(required=True, max_length=200)
    content = StringField(default="")
    tags = ListField(StringField(), default=list)
    user_id = ObjectIdField(required=True)
    created_at = DateTimeField(default=datetime.utcnow)
    updated_at = DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'notes',
        'indexes': [
            'user_id',
            ('user_id', 'title'),
            ('user_id', 'tags')
        ]
    }

# Pydantic Models for API validation (keeping existing structure)
class NoteCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    content: Optional[str] = Field(default="")
    tags: List[str] = Field(default_factory=list)
    
class NoteUpdate(BaseModel):
    title: Optional[str] = Field(default=None, max_length=200)
    content: Optional[str] = None
    tags: Optional[List[str]] = None
    
class NoteOut(BaseModel):
    id: str
    title: str
    content: str
    tags: List[str]
    user_id: str 
    created_at: datetime
    updated_at: datetime

        
