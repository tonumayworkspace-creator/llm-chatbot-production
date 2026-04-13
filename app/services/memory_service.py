from typing import Dict, List
from app.models.schemas import Message


class MemoryStore:
    def __init__(self):
        self.store: Dict[str, List[Message]] = {}

    def get_history(self, session_id: str) -> List[Message]:
        return self.store.get(session_id, [])

    def add_message(self, session_id: str, role: str, content: str):
        if session_id not in self.store:
            self.store[session_id] = []

        self.store[session_id].append(Message(role=role, content=content))


memory_store = MemoryStore()