"""
session_manager.py — In-Memory Session Store
=============================================
Tracks each customer's state in the conversation flow.
For production, replace with Redis or a database.
"""

from typing import Dict, Any


class SessionManager:
    def __init__(self):
        self._sessions: Dict[str, Dict[str, Any]] = {}

    def get(self, phone: str) -> Dict[str, Any]:
        if phone not in self._sessions:
            self._sessions[phone] = {"state": "start", "cart": {}}
        return self._sessions[phone]

    def set(self, phone: str, data: Dict[str, Any]):
        self._sessions[phone] = data

    def update(self, phone: str, data: Dict[str, Any]):
        session = self.get(phone)
        session.update(data)
        self._sessions[phone] = session

    def reset(self, phone: str):
        self._sessions[phone] = {"state": "start", "cart": {}}

    def delete(self, phone: str):
        self._sessions.pop(phone, None)

    def all_sessions(self) -> Dict[str, Any]:
        return self._sessions
