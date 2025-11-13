from services.simple_regex_checker import SimpleRegexChecker

class GrammarService:
    def __init__(self):
        self.checker = SimpleRegexChecker()

    def check(self, markdownText):
        return self.checker.check(markdownText)
