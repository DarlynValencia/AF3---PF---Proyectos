from services.note_service import NoteService
from services.markdown_renderer import MarkdownRenderer
from infrastructure.search_indexer import SearchIndexer

class NoteFacade:
    def __init__(self):
        self.noteService = NoteService()
        self.renderer = MarkdownRenderer()
        self.indexer = SearchIndexer()

    def uploadAndProcess(self, file):
        print(f"Archivo {file} procesado correctamente.")

    def save(self, markdownText):
        note = self.noteService.createNote(markdownText)
        self.indexer.onNoteSaved(note)

    def listNotes(self):
        return self.noteService.listNotes()

    def renderHtml(self, id):
        note = self.noteService.getNote(id)
        return self.renderer.toHtml(note.contentMarkdown)
