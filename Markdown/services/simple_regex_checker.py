import re

class SimpleRegexChecker:
    def check(self, markdownText):
        errors = []
        if re.search(r"\bortográfic\b", markdownText):
            errors.append("Palabra 'ortográfic' posiblemente incorrecta. ¿Quiso decir 'ortográfico'?")
        return errors
