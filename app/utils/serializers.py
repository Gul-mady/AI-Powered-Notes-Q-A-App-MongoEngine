from datetime import datetime
from bson import ObjectId


def serialize_note(doc) -> dict:
    # Handle both MongoEngine documents and regular dictionaries
    if hasattr(doc, 'to_mongo'):
        # MongoEngine document
        doc_dict = doc.to_mongo().to_dict()
    else:
        # Regular dictionary
        doc_dict = doc
    
    return {
        "id": str(doc_dict.get("_id")),
        "title": doc_dict.get("title", ""),
        "content": doc_dict.get("content", ""),
        "tags": doc_dict.get("tags", []),
        "user_id": str(doc_dict.get("user_id")),
        "created_at": doc_dict.get("created_at") if isinstance(doc_dict.get("created_at"), datetime) else None,
        "updated_at": doc_dict.get("updated_at") if isinstance(doc_dict.get("updated_at"), datetime) else None,
    }