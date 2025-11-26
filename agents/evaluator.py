from typing import Any, Dict
from project.core.a2a_protocol import AgentMessage, create_message
from project.core.observability import Observability
from project.memory.session_memory import SessionMemory
from project.core.context_engineering import build_evaluator_prompt_context


class Evaluator:
    def __init__(self, memory: SessionMemory, observability: Observability) -> None:
        self.memory = memory
        self.observability = observability

    def evaluate(self, message: AgentMessage) -> AgentMessage:
        trace_id = message.trace_id
        self.observability.log_event(
            trace_id,
            "Evaluator",
            "evaluation_started",
            {},
        )

        session_data = self.memory.get_session(message.session_id)
        _evaluator_context = build_evaluator_prompt_context(message.payload, session_data)

        classification: Dict[str, Any] = message.payload.get("classification", {})
        urgency = classification.get("urgency", "Medium")
        ticket_text = message.payload.get("ticket_text", "")

        if "password" in ticket_text.lower() and urgency.lower() == "low":
            classification["urgency"] = "High"

        final_payload: Dict[str, Any] = {
            "task_kind": message.payload.get("task_kind"),
            "ticket_text": ticket_text,
            "classification": classification,
            "summary": message.payload.get("summary", ""),
            "draft_response": message.payload.get("draft_response", ""),
            "approved": True,
        }

        final_message = create_message(
            session_id=message.session_id,
            trace_id=message.trace_id,
            source_agent="Evaluator",
            target_agent="MainAgent",
            message_type="evaluation_result",
            payload=final_payload,
        )

        self.observability.log_event(
            trace_id,
            "Evaluator",
            "evaluation_completed",
            {"approved": True},
        )
        return final_message
