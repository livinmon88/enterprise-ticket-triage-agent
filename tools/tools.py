from typing import Any, Dict


class ToolRegistry:
    def classify_text(self, text: str) -> Dict[str, Any]:
        lowered = text.lower()

        urgency = "Low"
        if any(word in lowered for word in ["error", "down", "urgent", "asap", "fail", "failed"]):
            urgency = "High"
        elif any(word in lowered for word in ["issue", "problem", "bug", "cannot", "can't"]):
            urgency = "Medium"

        category = "general"
        if any(w in lowered for w in ["billing", "invoice", "payment", "charge"]):
            category = "billing"
        elif any(w in lowered for w in ["login", "password", "signin", "account"]):
            category = "account_access"
        elif any(w in lowered for w in ["bug", "error", "crash", "down"]):
            category = "technical"

        if category == "billing":
            department = "Billing"
        elif category == "account_access":
            department = "Support"
        elif category == "technical":
            department = "Engineering"
        else:
            department = "Support"

        return {
            "urgency": urgency,
            "category": category,
            "department": department,
        }

    def summarize_text(self, text: str, max_length: int = 120) -> str:
        clean = " ".join(text.split())
        if len(clean) <= max_length:
            return clean
        truncated = clean[:max_length]
        if " " in truncated:
            truncated = truncated.rsplit(" ", 1)[0]
        return truncated + "..."

    def generate_response(self, original_text: str, summary: str, classification: Dict[str, Any]) -> str:
        urgency = classification.get("urgency", "Medium")
        category = classification.get("category", "general")
        department = classification.get("department", "Support")

        return (
            f"Thank you for contacting us. We've classified your request as '{category}' "
            f"and routed it to the '{department}' team with '{urgency}' urgency. "
            f"Here is a brief summary of your issue: {summary} "
            "Our team will review this and get back to you as soon as possible."
        )
