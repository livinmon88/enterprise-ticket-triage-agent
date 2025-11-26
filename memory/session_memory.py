from typing import Any, Dict, List


class SessionMemory:
    def __init__(self) -> None:
        self.sessions: Dict[str, Dict[str, Any]] = {}

    def get_session(self, session_id: str) -> Dict[str, Any]:
        if session_id not in self.sessions:
            self.sessions[session_id] = {"events": []}
        return self.sessions[session_id]

    def update_session(self, session_id: str, data: Dict[str, Any]) -> None:
        session = self.get_session(session_id)
        session.update(data)

    def append_event(self, session_id: str, event: Dict[str, Any]) -> None:
        session = self.get_session(session_id)
        session.setdefault("events", []).append(event)
