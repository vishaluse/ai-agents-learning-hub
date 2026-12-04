# Setup and troubleshooting

Install [Git](https://git-scm.com/downloads) and [Python 3.11 or newer](https://www.python.org/downloads/). Open Terminal on macOS or Linux, or PowerShell on Windows. Run commands from the repository folder unless a step says otherwise.

## Clone and try the offline demo

```bash
git clone https://github.com/vishaluse/ai-agents-learning-hub.git
cd ai-agents-learning-hub
python3 examples/01-simple-agent/main.py --demo
```

On Windows, use `py -3` in place of `python3`. The demo uses a scripted model response and ends with `125 × 8 = 1000.`

## Try the live model

Create a virtual environment for the dependencies. On macOS or Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
```

On Windows PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Create a project key in the [OpenAI API dashboard](https://platform.openai.com/api-keys). Set `OPENAI_API_KEY` in your local `.env` file, or provide it as an environment variable. Keep your key out of source files, commits, issues, and screenshots. If a key is exposed, revoke it and replace it. `OPENAI_MODEL` selects the function-calling model and defaults to `gpt-4.1-mini`.

From the repository root, run:

```bash
.venv/bin/python examples/01-simple-agent/main.py "What is 125 multiplied by 8?"
```

On Windows, use `.\.venv\Scripts\python.exe` in place of `.venv/bin/python`. The live mode sends the question and tool results to the API and can incur usage charges. See the [OpenAI API quickstart](https://developers.openai.com/api/docs/quickstart) for account setup.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Python is missing or older than 3.11 | Run `python3 --version` or `py -3 --version` and check the Python installation. |
| The example cannot find the SDK | Use the virtual environment's Python for both installing dependencies and running live mode. |
| No API key or HTTP 401 | Check `OPENAI_API_KEY`, the active project, and whether a shell variable is overriding the value in `.env`. |
| Model unavailable or insufficient quota | Check the project’s model access and API quota. If needed, set `OPENAI_MODEL` to a model your project can use. |
| Offline mode succeeds and live mode times out | Check internet access and the API connection. |
