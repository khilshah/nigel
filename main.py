import marimo

__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import requests

    return mo, requests


@app.cell
def _(requests):
    OLLAMA_URL = "http://localhost:11434/api/generate"
    MODEL = "llama3.2"

    def ollama_response(prompt: str, model: str = MODEL) -> str:
        response = requests.post(
            OLLAMA_URL,
            json={"model": model, "prompt": prompt, "stream": False},
            timeout=120,
        )
        response.raise_for_status()
        return response.json()["response"]

    return MODEL, ollama_response


@app.cell
def _(MODEL, mo):
    prompt = mo.ui.text_area(
        label="Prompt",
        placeholder="Ask llama3.2 anything…",
        full_width=True,
        rows=4,
    )
    run = mo.ui.run_button(label="Generate")
    mo.vstack(
        [
            mo.md(f"## Nigel · Ollama (`{MODEL}`)"),
            prompt,
            run,
        ]
    )
    return prompt, run


@app.cell
def _(mo, ollama_response, prompt, run):
    if not run.value:
        mo.stop(True, mo.md("_Enter a prompt and click Generate._"))

    with mo.status.spinner(title="Talking to Ollama…"):
        result = ollama_response(prompt.value)

    mo.md(result)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
