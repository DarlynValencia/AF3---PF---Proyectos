class SearchIndexer:
    def onNoteSaved(self, note):
        print(f"🔍 Índice actualizado: '{note.title}' guardada en el sistema.")
