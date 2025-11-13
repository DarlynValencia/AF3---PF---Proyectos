import markdown

class MarkdownRenderer:
    def toHtml(self, markdownText):
        return markdown.markdown(markdownText)
