from facade.note_facade import NoteFacade

class NoteController:
    def __init__(self):
        self.facade = NoteFacade()

    def uploadMarkdown(self, file):
        self.facade.uploadAndProcess(file)

    def saveNote(self, markdownText):
        self.facade.save(markdownText)

    def listNotes(self):
        notes = self.facade.listNotes()
        for note in notes:
            print(f"- {note.title} ({note.createdAt})")

    def getNoteHtml(self, id):
        html = self.facade.renderHtml(id)
        print(html)
