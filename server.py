"""Ollama server management."""

import subprocess
import time

import requests

OLLAMA_URL = "http://localhost:11434"
DEFAULT_MODEL = "llama3.2"


class OllamaServer:
    """Manages an Ollama server lifecycle."""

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

    def generate(self, prompt: str) -> str:
        """Send a prompt to Ollama and return the response."""
        response = requests.post(
            f"{self.url}/api/generate",
            json={"model": self.model, "prompt": prompt, "stream": False},
            timeout=120,
        )
        response.raise_for_status()
        return response.json()["response"]
