from app.models.note_model import NoteCreate, NoteUpdate, Note
from app.utils.serializers import serialize_note
from datetime import datetime, timezone
from bson import ObjectId
from fastapi import HTTPException, status
from app.utils.ai_service import ai_summary, ai_answer


async def create_note(body: NoteCreate, current_user: dict):
    user_id = current_user.get("id")
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid token payload")
    
    now = datetime.now(timezone.utc)
    
    note = Note(
        title=body.title,
        content=body.content or "",
        tags=body.tags or [],
        user_id=ObjectId(user_id),
        created_at=now,
        updated_at=now
    )
    
    note.save()
    return serialize_note(note)


async def get_notes(user_id: str):
    
    notes = Note.objects(user_id=ObjectId(user_id))
    return [serialize_note(note) for note in notes]
        
        
async def get_note_by_id(note_id: str, current_user: dict):
    try:
        
        note = Note.objects(
            id=note_id,
            user_id=ObjectId(current_user["id"])
        ).first()
        
        if not note:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Note not found")
        return serialize_note(note)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=str(e))
    

async def update_note(note_id: str, user_id: str, body: NoteUpdate):
    
    note = Note.objects(id=note_id, user_id=ObjectId(user_id)).first()
    if not note:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Note not found")
    
    update_data = {k: v for k, v in body.dict().items() if v is not None}
    update_data["updated_at"] = datetime.utcnow()
    
    
    note.update(**update_data)
    note.reload()
    
    return serialize_note(note)


async def delete_note(note_id: str, user_id: str):
    
    note = Note.objects(id=note_id, user_id=ObjectId(user_id)).first()
    if not note:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Note not found")
    
    note.delete()
    return {"message": "Note deleted successfully"} 


async def summarize_note(note_id: str, user_id: str):
    
    note = Note.objects(id=note_id, user_id=ObjectId(user_id)).first()
    if not note:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Note not found")
    
    summary = await ai_summary(note.title, note.content)
    return {"summary": summary}

async def answer_from_notes(question: str, user_id: str):
    
    notes = Note.objects(user_id=ObjectId(user_id))
    notes_texts = []
    
    for note in notes:
        notes_texts.append({
            "title": note.title,
            "content": note.content or "",
            "tags": note.tags or [],
        })
        
    if not notes_texts:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="No notes found for this user")
    
    context = "\n\n".join([f"Title: {note['title']}\n Content: {note['content']}\n Tags: {note['tags']}" for note in notes_texts])
    answer = await ai_answer(question, context)
    return {
        "question": question,
        "answer": answer
    }


async def search_notes(query: str, user_id: str):
    
    notes = Note.objects(
        user_id=ObjectId(user_id),
        __raw__={
            "$or": [
                {"title": {"$regex": query, "$options": "i"}},
                {"content": {"$regex": query, "$options": "i"}},
                {"tags": {"$regex": query, "$options": "i"}}
            ]
        }
    )
    
    return [serialize_note(note) for note in notes]