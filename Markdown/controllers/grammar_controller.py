from services.grammar_service import GrammarService

class GrammarController:
    def __init__(self):
        self.service = GrammarService()

    def checkGrammar(self, markdownText):
        errors = self.service.check(markdownText)
        if errors:
            print("Errores detectados:")
            for err in errors:
                print(f" - {err}")
        else:
            print("Sin errores gramaticales.")
