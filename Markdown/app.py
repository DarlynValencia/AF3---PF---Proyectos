from controllers.note_controller import NoteController
from controllers.grammar_controller import GrammarController

if __name__ == "__main__":
    note_controller = NoteController()
    grammar_controller = GrammarController()

    markdown_text = "# Hola mundo\nEsto es **Markdown** con error ortográfic."

    print("Subiendo nota...")
    note_controller.saveNote(markdown_text)

    print("\n Revisando gramática...")
    grammar_controller.checkGrammar(markdown_text)

    print("\n Listando notas guardadas...")
    note_controller.listNotes()

    print("\n Renderizando nota a HTML...")
    note_controller.getNoteHtml(1)
