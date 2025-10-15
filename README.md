# Weather Agent (tool_to_finaloutput)

A small example demonstrating how to register Python functions as tools for an AI agent using the `agents` helper library, and how to handle tool outputs with a custom final-output handler.

This repository contains a minimal agent with two function-tools:

- `get_weather(city: str) -> str` — returns a simple weather string for a city
- `get_temperature(city: str) -> str` — returns a simple temperature string for a city

The custom tool handler (`custom_tool_handler`) collects results from those tools and tells the agent whether to continue or emit a final output once both weather and temperature are available.

Files
- `main.py` — the agent and tools implementation. This is the entry point.
- `pyproject.toml` — project metadata (if present in your workspace).
- `.venv/` — recommended virtual environment (not included in repo).

Prerequisites
- Python 3.10+ (3.12 recommended if you use the same runtime from the examples)
- An OpenAI API key (if the `agents` setup uses OpenAI model backends)

Recommended packages
- agents
- openai
- python-dotenv

Quick setup (PowerShell)

```powershell
# 1) Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2) Install required packages
pip install agents openai python-dotenv

# Optional: if you have a pyproject/poetry setup, use the appropriate install command instead
# pip install -e .
```

Environment

- Place your OpenAI API key in an environment variable named `OPENAI_API_KEY` or create a `.env` file with the key, for example:

```
OPENAI_API_KEY=sk-...
```

The project uses python-dotenv to load `.env` automatically (see `main.py`).

Run

From the project root in PowerShell:

```powershell
uv run main.py
# or alternatively
python main.py
```

The code will invoke the agent, the agent may call the registered tools, and `custom_tool_handler` will process the tool outputs and eventually print a final output.

Notes & Troubleshooting

- Invalid function schema errors:
  - If the Responses / function schema errors like "Invalid schema for function 'addition'... schema must have a 'type' key" appear, ensure your function tools have type annotations for parameters and return values. The agents library uses those type annotations to build a valid JSON Schema for the model/tool registry.

- AttributeError: 'FunctionToolResult' has no attribute 'tool_name':
  - Different versions of `agents` (or the runtime) may expose different attributes on results returned from tools. `main.py` already guards access by checking `result.tool_name`, `result.name`, and `result.tool.name` (or `result.tool` when it's a string). If you still see attribute errors, please paste the full traceback here and I will adjust the handler to match your installed `agents` version.

- When running on Windows PowerShell, use `Activate.ps1` to activate the venv. If you prefer CMD, use `\.venv\Scripts\activate.bat`.

- If `uv run` prints nothing or exits, try running `python main.py` to see direct stdout/stderr.

# Weather Agent (tool_to_finaloutput)

A small example demonstrating how to register Python functions as tools for an AI agent using the `agents` helper library, and how to handle tool outputs with a custom final-output handler.

This repository contains a minimal agent with two function-tools:

- `get_weather(city: str) -> str` — returns a simple weather string for a city
- `get_temperature(city: str) -> str` — returns a simple temperature string for a city

The custom tool handler (`custom_tool_handler`) collects results from those tools and tells the agent whether to continue or emit a final output once both weather and temperature are available.

Files
- `main.py` — the agent and tools implementation. This is the entry point.
- `pyproject.toml` — project metadata (if present in your workspace).
- `.venv/` — recommended virtual environment (not included in repo).

Prerequisites
- Python 3.10+ (3.12 recommended if you use the same runtime from the examples)
- An OpenAI API key (if the `agents` setup uses OpenAI model backends)

Recommended packages
- agents
- openai
- python-dotenv

Quick setup (PowerShell)

```powershell
# 1) Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2) Install required packages
pip install agents openai python-dotenv

# Optional: if you have a pyproject/poetry setup, use the appropriate install command instead
# pip install -e .
```

Environment

- Place your OpenAI API key in an environment variable named `OPENAI_API_KEY` or create a `.env` file with the key, for example:

```
OPENAI_API_KEY=sk-...
```

The project uses python-dotenv to load `.env` automatically (see `main.py`).

Run

From the project root in PowerShell:

```powershell
uv run main.py
# or alternatively
python main.py
```

The code will invoke the agent, the agent may call the registered tools, and `custom_tool_handler` will process the tool outputs and eventually print a final output.

Input types and examples

- Accepted input: natural language strings (plain text). The agent is designed to accept conversational queries such as:
  - "Tell me the weather in Lahore"
  - "What is the temperature in Lahore?"
  - "Tell me both the weather and temperature in Lahore"

- The tools themselves accept a single string parameter representing a city name:
  - `get_weather(city: str)` — call with `"Lahore"` → returns `"The weather in Lahore is sunny"`
  - `get_temperature(city: str)` — call with `"Lahore"` → returns `"The temperature in Lahore is 30°C"`

Examples and expected behavior

1) Single request for weather

Input: "Tell me the weather in Lahore"

What happens:
- The agent will likely call the `get_weather` tool and return a weather string.
- The custom handler is written so that if it sees only a weather result but not a temperature result, it will return `is_final_output=False` with a small message asking to continue (it signals the agent to continue); this causes the agent to try to obtain the missing temperature next.

Expected handler response (intermediate):
"Got weather info. Now getting temperature..."

After the temperature tool runs, final output will look like:
"✅ The weather in Lahore is sunny. The temperature in Lahore is 30°C."

2) Single request asking both values together

Input: "Tell me the weather and temperature in Lahore"

What happens:
- The agent may call both `get_weather` and `get_temperature` tools (depending on how the model plans). Once both results are present, the handler returns a final output containing both pieces of information.

Expected final output:
"✅ The weather in Lahore is sunny. The temperature in Lahore is 30°C."

How the handler decides to continue vs stop

- The current `custom_tool_handler` inspects the collected `tool_results` and:
  - If it finds a weather result but not a temperature result, it returns `is_final_output=False` and a short message. That tells the runner to continue the turn (ask the model to produce more actions) so the missing result can be obtained.
  - If it finds both weather and temperature, it returns `is_final_output=True` and a combined final output string. That tells the runner to stop and present the final output.

- In short: one result (weather) triggers continuation; both results trigger final output. You can change this behavior by editing `custom_tool_handler` to return `is_final_output=True` earlier (for example, if you want to stop as soon as the weather is available).

Notes & Troubleshooting

- Invalid function schema errors:
  - If the Responses / function schema errors like "Invalid schema for function 'addition'... schema must have a 'type' key" appear, ensure your function tools have type annotations for parameters and return values. The agents library uses those type annotations to build a valid JSON Schema for the model/tool registry.

- AttributeError: 'FunctionToolResult' has no attribute 'tool_name':
  - Different versions of `agents` (or the runtime) may expose different attributes on results returned from tools. `main.py` already guards access by checking `result.tool_name`, `result.name`, and `result.tool.name` (or `result.tool` when it's a string). If you still see attribute errors, please paste the full traceback here and I will adjust the handler to match your installed `agents` version.

- When running on Windows PowerShell, use `Activate.ps1` to activate the venv. If you prefer CMD, use `\.venv\Scripts\activate.bat`.

- If `uv run` prints nothing or exits, try running `python main.py` to see direct stdout/stderr.

Further improvements (suggestions)

- Add a `requirements.txt` or fully configure `pyproject.toml` to allow reproducible installs.
- Add debug logging for `tool_results` in `custom_tool_handler` to observe the exact structure of returned objects.
- Add unit tests for `custom_tool_handler` that mock `FunctionToolResult` shapes used by your installed `agents` version.

Contact / Next steps

If you want, I can:
- Run the script here and paste the output/logs (if you want me to execute commands).
- Add debug prints/logging to `main.py` so you can see the exact `tool_results` shapes coming from the library.
- Create a small `requirements.txt` based on the current environment.

---

If you'd like any of the follow-ups above, tell me which one and I'll implement it.
