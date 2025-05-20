Code/
├── App/                            # Core application logic and orchestration
│   ├── CodeMappings.json               # Configuration mapping for LLMs | Status: Copied from last iteration
│   ├── LLM_Thread.py                   # LLM orchestration logic | Status: Not started
│   ├── SlackThread.py                  # Slack communication thread | Status: Not started
│   ├── EmailThread.py                  # Email communication thread | Status: Not started
│   ├── app.py                          # Main entry point for the application | Status: Not started
│   └── __init__.py
│
├── Models/                         # LLM wrappers for debugging and bug resolution
│   ├── DebuggerLLM.py                  # LLM for debugging code | Status: Not started
│   ├── FinderLLM.py                    # LLM for finding bugs | Status: Basic functionality Completed
│   ├── MappingLLM.py                   # LLM for mapping code | Status: Basic functionality Completed
│   ├── TesterLLM.py                    # LLM for testing code | Status: Not started
│   └── __init__.py
│
├── Prompts/                        # Prompt templates for each LLM model
│   ├── DebuggerLLM_prompts.py          # Prompt templates for debugging LLM | Status: Not started
│   ├── FinderLLM_prompts.py            # Prompt templates for finding LLM | Status: First Prompt Completed
│   ├── MappingLLM_prompts.py           # Prompt templates for mapping LLM | Status: First Prompt Completed
│   ├── TesterLLM_prompts.py            # Prompt templates for testing LLM | Status: Not started
│   └── __init__.py
│
├── Env/                            # Configuration and environment variables
│   ├── .env.common                     # Shared environment config
│   ├── .env.secrets                    # API keys and secrets (excluded from Git)
│   ├── logger.py                       # Logging configuration | Status: Basic functionality Completed
│   └── __init__.py
│
├── Listeners/                      # Interfaces for external communication
│   ├── SlackListener.py                # Slack communication interface | Status: Basic functionality Completed
│   ├── EmailListener.py                # Email communication interface | Status: Basic functionality Completed
│   └── __init__.py
│
└── __init__.py                     # Root-level module initialization