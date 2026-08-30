import marimo

__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    from server import OllamaServer

    return OllamaServer, mo


@app.cell
def _(OllamaServer, mo):
    ollama = OllamaServer()

    with mo.status.spinner(title="Starting Ollama…"):
        ollama.start()

    return (ollama,)


@app.cell
def _(mo, ollama):
    prompt = mo.ui.text_area(
        label="Prompt",
        placeholder=f"Ask {ollama.model} anything…",
        full_width=True,
        rows=4,
    )
    run = mo.ui.run_button(label="Generate")
    stop_btn = mo.ui.run_button(label="Stop Server", kind="danger")

    mo.vstack(
        [
            mo.md(f"## Nigel · Ollama (`{ollama.model}`)"),
            prompt,
            mo.hstack([run, stop_btn], justify="start", gap=1),
        ]
    )
    return prompt, run, stop_btn


@app.cell
def _(mo, ollama, prompt, run, stop_btn):
    # Handle stop
    if stop_btn.value:
        ollama.stop()

    # Handle generate (restart if needed)
    result = None
    tools_used = []
    if run.value:
        if not ollama.is_running():
            with mo.status.spinner(title="Restarting Ollama…"):
                ollama.start()

        with mo.status.spinner(title="Talking to Ollama…"):
            result, tools_used = ollama.chat(prompt.value)

    # Status callout
    status = (
        mo.callout("Server is running.", kind="success")
        if ollama.is_running()
        else mo.callout("Server is stopped.", kind="warn")
    )

    # Output
    if result:
        parts = []
        if tools_used:
            parts.append(f"**Tools used:** {', '.join(tools_used)}")
        parts.append(result)
        content = mo.md("\n\n".join(parts))
    else:
        content = mo.md("_Enter a prompt and click Generate._")
    mo.vstack([status, content])


if __name__ == "__main__":
    app.run()
