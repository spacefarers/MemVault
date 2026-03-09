from __future__ import annotations

from typing import Any, Dict, List

import httpx

from ..config import get_settings
from .base import LLMClient, SummaryResult


SYSTEM_PROMPT = (
    "You are a concise assistant that summarizes documents for retrieval. "
    "Given the raw text, produce a short title and a dense summary."
)


class OpenAICompatibleLLMClient(LLMClient):
    def __init__(self) -> None:
        settings = get_settings()
        self._base = settings.llm_api_base.rstrip("/")
        self._key = settings.llm_api_key
        self._model = settings.llm_model

    def _post(self, path: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        url = f"{self._base}{path}"
        headers = {"Authorization": f"Bearer {self._key}"}
        with httpx.Client(timeout=120) as client:
            resp = client.post(url, headers=headers, json=payload)
            resp.raise_for_status()
            return resp.json()

    def summarize_document(self, text: str) -> SummaryResult:
        messages: List[Dict[str, str]] = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": (
                    "Summarize the following document. "
                    "Return two lines: first a short title, then a summary.\n\n"
                    f"{text[:8000]}"
                ),
            },
        ]

        payload: Dict[str, Any] = {
            "model": self._model,
            "messages": messages,
        }
        data = self._post("/chat/completions", payload)
        content = data["choices"][0]["message"]["content"]
        lines = [l.strip() for l in content.splitlines() if l.strip()]
        if not lines:
            return SummaryResult(title="", summary="")
        title = lines[0]
        summary = "\n".join(lines[1:]) if len(lines) > 1 else ""
        return SummaryResult(title=title, summary=summary)

