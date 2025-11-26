from typing import Any, Dict, Optional

from project.agents.planner import Planner
from project.agents.worker import Worker
from project.agents.evaluator import Evaluator
from project.tools.tools import ToolRegistry
from project.memory.session_memory import SessionMemory
from project.core.observability import Observability
from project.core.a2a_protocol import AgentMessage


class MainAgent:
    def __init__(self) -> None:
        self.observability = Observability()
        self.memory = SessionMemory()
        self.tools = ToolRegistry()

        self.planner = Planner(self.memory, self.observability)
        self.worker = Worker(self.tools, self.memory, self.observability)
        self.evaluator = Evaluator(self.memory, self.observability)

    def handle_message(self, user_input: str) -> Dict[str, Any]:
        session_id = "session-1"
        ticket_id = "ticket-1"

        trace_id = self.observability.start_trace(ticket_id)
        session = self.memory.get_session(session_id)
        session["last_input"] = user_input

        plan_messages = self.planner.plan(user_input, session_id, trace_id)

        result_message: Optional[AgentMessage] = None
        for msg in plan_messages:
            if msg.target_agent == "Worker":
                result_message = self.worker.handle_task(msg)

        if result_message is None:
            raise RuntimeError("Planner did not produce a task for Worker.")

        evaluation_message = self.evaluator.evaluate(result_message)
        final = evaluation_message.payload

        response_text = final.get("draft_response", "No response generated.")

        self.memory.append_event(
            session_id,
            {
                "type": "final",
                "data": final,
            },
        )

        self.observability.end_trace(trace_id, "completed")

        return {
            "response": response_text,
            "classification": final.get("classification", {}),
            "summary": final.get("summary", ""),
        }


def run_agent(user_input: str):
    agent = MainAgent()
    result = agent.handle_message(user_input)
    return result["response"]
