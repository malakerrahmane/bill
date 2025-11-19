import uuid

class Bill:
    def __init__(self, items):
        self.id = uuid.uuid4()
        self.items = items
