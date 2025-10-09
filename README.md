# CREW - CrewAI Development System

An automated project generation system powered by CrewAI that uses AI agents to design, implement, and test software projects.

## Features

- **Multi-Agent Architecture**: Uses specialized AI agents (Architect, Developer, Tester) to handle different aspects of project creation
- **Flexible Technology Stack**: Supports multiple frameworks including Streamlit, React, Vue, and more
- **Automated Code Generation**: Creates complete, functional codebases with proper structure
- **Built-in Testing**: Automatically generates comprehensive test suites
- **Documentation**: Creates detailed README files and documentation for generated projects

## Installation

### Prerequisites

- Python 3.10 or higher
- OpenAI API key or Anthropic API key

### Setup

1. Clone the repository:
```bash
git clone https://github.com/vivek-unify/CREW.git
cd CREW
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Or install in development mode:
```bash
pip install -e .
```

3. Configure environment variables:
```bash
cp .env.example .env
# Edit .env and add your API keys
```

## Usage

### Running the System

```bash
python -m crew.main
```

Or if installed via pip:
```bash
crew
```

The system will prompt you for:
- Project name
- Project description
- Key features
- Technology stack (defaults to Streamlit if not specified)

### Example

```bash
$ python -m crew.main

🚀 CrewAI Development System 🚀
================================
Enter the project name: Task Manager
Enter a detailed description of the project: A simple task management application
List key features (comma separated): Add tasks, Mark complete, Filter by status
Enter the technology stack (leave blank for Streamlit-based solution):

💡 No technology stack specified. Defaulting to Streamlit for frontend with Python backend.
```

## Project Structure

```
CREW/
├── crew/                   # Main package
│   ├── __init__.py        # Package initialization
│   ├── agents.py          # AI agent definitions
│   ├── config.py          # Configuration management
│   ├── file_writer.py     # File creation tool
│   ├── main.py            # Main entry point
│   └── task_factory.py    # Task creation factory
├── .env.example           # Example environment configuration
├── .gitignore             # Git ignore rules
├── pyproject.toml         # Project configuration and build settings
├── requirements.txt       # Python dependencies
├── setup.py               # Package setup
└── README.md              # This file
```

## Configuration

Configuration is managed through environment variables (`.env` file):

- `OPENAI_API_KEY`: Your OpenAI API key
- `ANTHROPIC_API_KEY`: Your Anthropic API key (for Claude models)
- `DEFAULT_LLM_PROVIDER`: Choose between "openai" or "anthropic" (default: openai)
- `DEFAULT_LLM_MODEL`: Model to use (default: gpt-4-turbo)
- `LOG_LEVEL`: Logging level (default: INFO)
- `OUTPUT_BASE_DIR`: Directory for generated projects (default: ./generated_projects)

## Agents

### Architect Agent
- Designs system architecture
- Creates UI/UX specifications
- Defines project structure
- Uses GPT-4o for design decisions

### Developer Agent
- Implements code based on architecture
- Creates functional components
- Writes clean, maintainable code
- Uses O3-mini for code generation

### Tester Agent
- Creates comprehensive test suites
- Writes unit and integration tests
- Ensures code coverage
- Uses GPT-4o for test generation

## Code Quality

The project follows Python best practices:
- Type hints for better code clarity
- Comprehensive docstrings
- Proper import structure
- PEP 8 compliant formatting
- Linting configuration (Black, isort, mypy, pylint)

## Development

### Running with Development Tools

```bash
# Format code
black crew/

# Sort imports
isort crew/

# Type checking
mypy crew/

# Linting
pylint crew/
```

## Generated Projects

Projects are generated in subdirectories with the pattern `{project_name}_project/`.

Each generated project includes:
- Complete source code
- Configuration files
- Test suite
- Documentation (README.md)
- Architecture documentation

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please open an issue on GitHub.
