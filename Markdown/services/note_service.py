from domain.note import Note
from domain.note_repository import NoteRepository
from datetime import datetime

class NoteService:
    def __init__(self):
        self.repo = NoteRepository()

    def createNote(self, markdownText):
        note = Note(title="Nueva Nota", contentMarkdown=markdownText, createdAt=datetime.now())
        self.repo.save(note)
        return note

    def getNote(self, id):
        return self.repo.findById(id)

    def listNotes(self):
        return self.repo.findAll()
