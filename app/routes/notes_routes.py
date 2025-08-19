from fastapi import APIRouter, Depends, status
from app.utils.deps import get_current_user
from app.models.note_model import NoteCreate, NoteOut, NoteUpdate
from app.services.note_service import create_note, get_notes, get_note_by_id, update_note, delete_note, summarize_note, answer_from_notes, search_notes


router = APIRouter(prefix="/api/v1/notes", tags=["Notes"])

# create a note
@router.post("/create_note", response_model=NoteOut, status_code=status.HTTP_201_CREATED)
async def create_note(body: NoteCreate, current_user: dict = Depends(get_current_user)):
    return await create_note(body, current_user)

# Get all notes of a user 
@router.get("/all_notes")
async def list_notes(user=Depends(get_current_user)):
    return await get_notes(user["id"])


#get notes by id 
@router.get("/{note_id}")
async def get_single_note(note_id: str, user=Depends(get_current_user)):
    return await get_note_by_id(note_id, user)


#update notes of user
@router.put("/update_note/{note_id}")
async def update_note_route(
    note_id: str,
    body: NoteUpdate,
    current_user=Depends(get_current_user)
):
    return await update_note(note_id, current_user["id"], body)

#delete note
@router.delete("/delete_note/{note_id}")
async def delete_single_note(note_id: str, current_user=Depends(get_current_user)):
    return await delete_note(note_id, current_user["id"])


# summarize notes
@router.post("/summary/{note_id}")
async def summarize_note_route(note_id: str, current_user: dict = Depends(get_current_user)):
    return await summarize_note(note_id, current_user["id"]) # idhr "id" nhi lgai lets see


# answer question
@router.post("/question")
async def ask_question_route(payload: dict, current_user: dict = Depends(get_current_user)):
    return await answer_from_notes(payload.get("question"), current_user["id"]) # idhr "id" nhi lai lets see


# search notes
@router.get("/search/")
async def search_notes_route(query: str, current_user: dict = Depends(get_current_user)):
    return await search_notes(query, current_user["id"])
