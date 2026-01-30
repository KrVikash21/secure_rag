from typing import List
from langchain.schema import BaseMessage
from langchain_openai import ChatOpenAI
import os
import logging

logger = logging.getLogger(__name__)


class LLMClient:
    """
    Centralized LLM client.
    Designed for enterprise usage:
    - Deterministic defaults
    - Swappable backend (vLLM, Ollama, OpenAI-compatible)
    - Timeout & retry safety
    """

    def __init__(self):
        self.provider = os.getenv("LLM_PROVIDER", "vllm")

        if self.provider == "vllm":
            self._init_vllm()
        else:
            raise ValueError(f"Unsupported LLM_PROVIDER: {self.provider}")

    def _init_vllm(self):
        self.client = ChatOpenAI(
            openai_api_base=os.getenv("VLLM_BASE_URL", "http://vllm:8001/v1"),
            openai_api_key=os.getenv("VLLM_API_KEY", "EMPTY"),
            model=os.getenv("LLM_MODEL", "mistral"),
            temperature=float(os.getenv("LLM_TEMPERATURE", "0.0")),
            max_tokens=int(os.getenv("LLM_MAX_TOKENS", "512")),
            timeout=int(os.getenv("LLM_TIMEOUT", "30")),
            max_retries=int(os.getenv("LLM_MAX_RETRIES", "2")),
        )

        logger.info("Initialized vLLM-backed ChatOpenAI client")

    def generate(self, messages: List[BaseMessage]) -> str:
        """
        Execute an LLM call with structured messages.
        """
        try:
            response = self.client(messages)
            return response.content
        except Exception as exc:
            logger.exception("LLM invocation failed")
            raise RuntimeError("LLM request failed") from exc


# Singleton-style instance (safe for FastAPI)
llm_client = LLMClient()
