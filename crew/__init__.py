"""CrewAI Development System - Automated project generation with AI agents."""
from .agents import ARCHITECT_AGENT, DEVELOPER_AGENT, TESTER_AGENT
from .agents import Architect_agent, Developer_agent, Tester_agent  # backwards compatibility
from .file_writer import write_file
from .task_factory import TaskFactory
from .config import Config, config

__version__ = "0.1.0"

__all__ = [
    "ARCHITECT_AGENT",
    "DEVELOPER_AGENT",
    "TESTER_AGENT",
    "Architect_agent",
    "Developer_agent",
    "Tester_agent",
    "write_file",
    "TaskFactory",
    "Config",
    "config",
]
