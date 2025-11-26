from typing import Any, Dict, List
from project.core.a2a_protocol import AgentMessage, create_message
from project.core.observability import Observability
from project.memory.session_memory import SessionMemory
from project.core.context_engineering import build_planner_prompt_context


class Planner:
    def __init__(self, memory: SessionMemory, observability: Observability) -> None:
        self.memory = memory
        self.observability = observability

    def plan(self, ticket_text: str, session_id: str, trace_id: str) -> List[AgentMessage]:
        session_data = self.memory.get_session(session_id)
        _planner_context = build_planner_prompt_context(ticket_text, session_data)

        self.observability.log_event(
            trace_id,
            "Planner",
            "plan_created",
            {"session_id": session_id},
        )

        payload: Dict[str, Any] = {
            "task_kind": "triage_ticket",
            "ticket_text": ticket_text,
            "required_outputs": [
                "urgency",
                "category",
                "department",
                "summary",
                "draft_response",
            ],
        }

        message = create_message(
            session_id=session_id,
            trace_id=trace_id,
            source_agent="Planner",
            target_agent="Worker",
            message_type="task_request",
            payload=payload,
        )
        return [message]
