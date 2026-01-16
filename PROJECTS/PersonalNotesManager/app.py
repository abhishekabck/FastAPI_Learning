from fastapi import FastAPI, HTTPException
app = FastAPI()

# Storage
class NotesManager:
    class Note:
        Id = 0
        def __init__(self, title, content, tags):
            self.id = NotesManager.Note.Id
            self.title = title
            self.content = content
            self.tags = {tag.lower() for tag in tags}
            NotesManager.Note.Id += 1
        
        def containsTag(self, tag) -> bool:
            return tag.lower() in self.tags
        
        def to_dict(self):
            return {
                "id": self.id,
                "title": self.title,
                "content": self.content,
                "tags": list(self.tags)
            }
    
    def __init__(self):
        self.__local = []
    
    def addNote(self, title, content, tags):
        note = self.Note(title, content, tags)
        self.__local.append(note)
        return note
    
    def getAllNotes(self):
        return [note.to_dict() for note in self.__local]
    
    def getNoteById(self, id):
        for note in self.__local:
            if note.id == id:
                return note
        return None
    
    def getNotesByTag(self, tag):
        if tag is None:
            return self.getAllNotes()
        return [
            note.to_dict()
            for note in self.__local
            if note.containsTag(tag)
        ]

storage = NotesManager()


@app.get("/")
def intro():
    return {"message": "This is API For PersonalNotesManager"}


@app.post('/notes')
def addNote(title: str, content: str, tags: list[str]):
    if not title or not content or not tags:
        raise HTTPException(status_code=400, detail="Invalid note data")
    
    note = storage.addNote(title, content, tags)
    return note.to_dict()


@app.get("/notes")
def getAllNotes(tag: str | None = None):
    return storage.getNotesByTag(tag)


@app.get("/notes/{note_id}")
def getNote(note_id: int):
    note = storage.getNoteById(note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note.to_dict()