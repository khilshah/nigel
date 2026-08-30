"""Ollama server management."""

import subprocess
import time

import requests

from utils import TOOLS, execute

OLLAMA_URL = "http://localhost:11434"
DEFAULT_MODEL = "llama3.2"


class OllamaServer:
    """Manages Ollama server lifecycle and chat."""

    def __init__(self, model: str = DEFAULT_MODEL, url: str = OLLAMA_URL):
        self.model = model
        self.url = url
        self._process: subprocess.Popen | None = None

    def is_running(self) -> bool:
        """Check if Ollama server is responding."""
        try:
            response = requests.get(f"{self.url}/api/tags", timeout=2)
            return response.status_code == 200
        except requests.RequestException:
            return False

    def start(self, timeout: int = 60):
        """Start Ollama server if not already running."""
        if self.is_running():
            return

        self._process = subprocess.Popen(
            ["ollama", "serve"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        start_time = time.time()
        while time.time() - start_time < timeout:
            if self.is_running():
                return
            time.sleep(0.5)

    def stop(self):
        """Stop the Ollama server."""
        if self._process:
            self._process.terminate()
            self._process.wait(timeout=5)
            self._process = None
        else:
            subprocess.run(["pkill", "-x", "ollama"], capture_output=True)

    def chat(self, prompt: str) -> tuple[str, list[str]]:
        """Chat with tool support. Returns (response, tools_used)."""
        messages = [
            {"role": "system", "content": "You are Nigel, a helpful assistant."},
            {"role": "user", "content": prompt},
        ]

        response, tool_calls = self._call_chat(messages, tools=TOOLS)

        if not tool_calls:
            return response, []

        tools_used = []
        results = []
        for call in tool_calls:
            name = call["function"]["name"]
            args = call["function"].get("arguments") or {}
            result, formatted = execute(name, args)
            results.append(result)
            tools_used.append(formatted)

        messages.append({
            "role": "user",
            "content": f"Here are the search results:\n\n{chr(10).join(results)}\n\nUsing this information, answer my original question.",
        })

        response, _ = self._call_chat(messages, tools=None)
        return response, tools_used

    def _call_chat(self, messages: list, tools: list | None) -> tuple[str, list]:
        """Make a chat API call. Returns (content, tool_calls)."""
        payload = {"model": self.model, "messages": messages, "stream": False}
        if tools:
            payload["tools"] = tools

        response = requests.post(f"{self.url}/api/chat", json=payload, timeout=120)
        response.raise_for_status()
        message = response.json()["message"]

        content = (message.get("content") or "").strip()
        tool_calls = message.get("tool_calls") or []
        return content, tool_calls
