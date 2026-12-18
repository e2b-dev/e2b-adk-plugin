"""Interactive example: a live terminal shell backed by E2B.

Unlike the one-shot scripts in ``examples/``, this exposes a module-level
``app`` that the ADK CLI discovers, so you get a real REPL::

    uv run --extra examples adk run examples/interactive

Every turn you type drives the same E2B sandbox tools (``run_code``,
``run_command``, ``write_file``, ...) the other examples use. The sandbox is
created lazily on the first tool call, so importing this module (which the
CLI does at startup) touches no network. A live session needs ``E2B_API_KEY``
plus a model key (e.g. ``GOOGLE_API_KEY``) in the environment.
"""

from __future__ import annotations

try:
    # Optional convenience: load a local .env if python-dotenv is installed
    # (it ships in the `examples` extra). Absence must not break import.
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

from google.adk.agents import Agent
from google.adk.apps import App

from e2b_adk import E2BPlugin

INSTRUCTION = """You are a coding assistant with a real Linux sandbox. You can
run code, run shell commands, and read/write files via your tools. Prefer to
*execute* things to verify them rather than guessing. Report what you actually
ran and observed."""

# The CLI's agent loader checks for a module-level ``app`` before ``root_agent``;
# exposing the App (not just the Agent) registers the plugin's lifecycle hooks,
# not only its tools.
_plugin = E2BPlugin(metadata={"example": "interactive"})
root_agent = Agent(
    model="gemini-2.5-flash",
    name="interactive",
    instruction=INSTRUCTION,
    tools=_plugin.get_tools(),
)
app = App(name="interactive_app", root_agent=root_agent, plugins=[_plugin])
