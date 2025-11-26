from typing import Any, Dict


def build_planner_prompt_context(ticket_text: str, session_data: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "role": "planner",
        "ticket_text": ticket_text,
        "session": session_data,
    }


def build_worker_prompt_context(task_payload: Dict[str, Any], session_data: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "role": "worker",
        "task": task_payload,
        "session": session_data,
    }


def build_evaluator_prompt_context(result_payload: Dict[str, Any], session_data: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "role": "evaluator",
        "result": result_payload,
        "session": session_data,
    }
