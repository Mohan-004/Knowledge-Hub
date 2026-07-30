from fastapi import FastAPI, HTTPException
from knowledge_hub import KnowledgeHub

from pydantic import BaseModel
class NoteCreate(BaseModel) :
    title : str
    category : str
    content : str

Notes = KnowledgeHub("knowledge_hub.db")
app = FastAPI()

@app.get("/")
def home():
    return {"message" : "KnowledgeHub API is running!"}

@app.get("/notes")
def get_notes():
    return Notes.get_all_notes()

@app.get("/notes/{note_id}")
def get_notes(note_id : int):
    note =  Notes.get_note(note_id)

    if note is None :
        raise HTTPException(status_code = 404, detail = "Note not found")

    return note

@app.post("/notes")
def create_notes(note : NoteCreate):
    new_id = Notes.create_note(note.title, note.category, note.content)

    return {"new_id" : new_id}

@app.delete("/notes/{note_id}")
def delete(note_id : int) :
    status = Notes.delete_note(note_id)
    if status is False :
            raise HTTPException(status_code = 404, detail = "Note not found")
    return {"status":"Note deleted !"}

class UpdateNote(BaseModel):
    title : str | None = None
    category : str | None = None
    content : str | None = None 

@app.patch("/notes/{note_id}")
def update_note(note_id : int, notes : UpdateNote):
    status = Notes.update_note(note_id, notes.title, notes.category, notes.content)

    if not status :
        raise HTTPException(status_code= 404, detail = "Note not found to update")
    return {"status" : "Note updated !"}
