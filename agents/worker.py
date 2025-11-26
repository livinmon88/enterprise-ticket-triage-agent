from typing import Any, Dict
from project.core.a2a_protocol import AgentMessage, create_message
from project.tools.tools import ToolRegistry
from project.core.observability import Observability
from project.memory.session_memory import SessionMemory
from project.core.context_engineering import build_worker_prompt_context


class Worker:
    def __init__(self, tools: ToolRegistry, memory: SessionMemory, observability: Observability) -> None:
        self.tools = tools
        self.memory = memory
        self.observability = observability

    def handle_task(self, message: AgentMessage) -> AgentMessage:
        trace_id = message.trace_id
        self.observability.log_event(
            trace_id,
            "Worker",
            "task_received",
            {"task_kind": message.payload.get("task_kind")},
        )

        session_data = self.memory.get_session(message.session_id)
        _worker_context = build_worker_prompt_context(message.payload, session_data)

        ticket_text: str = message.payload["ticket_text"]
        classification = self.tools.classify_text(ticket_text)
        summary = self.tools.summarize_text(ticket_text)
        draft_response = self.tools.generate_response(ticket_text, summary, classification)

        result_payload: Dict[str, Any] = {
            "task_kind": message.payload.get("task_kind"),
            "ticket_text": ticket_text,
            "classification": classification,
            "summary": summary,
            "draft_response": draft_response,
        }

        result_message = create_message(
            session_id=message.session_id,
            trace_id=message.trace_id,
            source_agent="Worker",
            target_agent="Evaluator",
            message_type="task_result",
            payload=result_payload,
        )

        self.observability.log_event(
            trace_id,
            "Worker",
            "task_completed",
            {"task_kind": message.payload.get("task_kind")},
        )
        return result_message
