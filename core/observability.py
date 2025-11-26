from typing import Any, Dict, List
from datetime import datetime
import uuid


class Observability:
    def __init__(self) -> None:
        self.events: List[Dict[str, Any]] = []

    def start_trace(self, ticket_id: str) -> str:
        trace_id = str(uuid.uuid4())
        self.log_event(trace_id, "system", "start_trace", {"ticket_id": ticket_id})
        return trace_id

    def log_event(self, trace_id: str, agent: str, event_type: str, metadata: Dict[str, Any]) -> None:
        event = {
            "trace_id": trace_id,
            "agent": agent,
            "event_type": event_type,
            "metadata": metadata,
            "timestamp": datetime.utcnow().isoformat(),
        }
        self.events.append(event)
        print(
            f"[{event['timestamp']}] trace={trace_id} "
            f"agent={agent} event={event_type} metadata={metadata}"
        )

    def end_trace(self, trace_id: str, status: str = "completed") -> None:
        self.log_event(trace_id, "system", "end_trace", {"status": status})
