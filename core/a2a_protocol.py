from dataclasses import dataclass, field
from typing import Any, Dict
from datetime import datetime
import uuid


@dataclass
class AgentMessage:
    message_id: str
    trace_id: str
    session_id: str
    source_agent: str
    target_agent: str
    message_type: str
    payload: Dict[str, Any]
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())


def create_message(
    session_id: str,
    trace_id: str,
    source_agent: str,
    target_agent: str,
    message_type: str,
    payload: Dict[str, Any],
) -> AgentMessage:
    return AgentMessage(
        message_id=str(uuid.uuid4()),
        trace_id=trace_id,
        session_id=session_id,
        source_agent=source_agent,
        target_agent=target_agent,
        message_type=message_type,
        payload=payload,
    )
