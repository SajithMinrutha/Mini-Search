class Document:
    def __init__(self, doc_id, content):
        self.id = doc_id
        self.content = content

    def get_content(self):
        return self.content
