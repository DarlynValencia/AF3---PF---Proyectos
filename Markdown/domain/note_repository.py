class NoteRepository:
    def __init__(self):
        self.notes = []

    def save(self, note):
        self.notes.append(note)

    def findById(self, id):
        for note in self.notes:
            if note.id == id:
                return note
        return None

    def findAll(self):
        return self.notes
