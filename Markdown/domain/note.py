class Note:
    _id_counter = 1

    def __init__(self, title, contentMarkdown, createdAt):
        self.id = Note._id_counter
        Note._id_counter += 1
        self.title = title
        self.contentMarkdown = contentMarkdown
        self.createdAt = createdAt
