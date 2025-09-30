# AI Configuration File
# Configure your preferred LLM API here

# Choose your LLM provider: openai, anthropic, gemini, ollama, custom
LLM_PROVIDER = "gemini"

# API Key (get from respective providers)
API_KEY = "XXX"  # For Gemini

# Model Configuration
OPENAI_MODEL = "gpt-4o-mini"  # or gpt-4, gpt-3.5-turbo
ANTHROPIC_MODEL = "claude-3-5-sonnet-20241022"  # or claude-3-haiku-20240307
GEMINI_MODEL = "gemini-2.5-pro"  # Fast and good quality

# Ollama Configuration (for local LLM)
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3"

# Custom API Configuration
CUSTOM_API_URL = "https://your-api-endpoint.com/v1/chat/completions"
CUSTOM_API_KEY = "your-custom-api-key"
CUSTOM_MODEL = "your-model-name"

# Generation Parameters
TEMPERATURE = 0.7  # 0.0 to 1.0 (higher = more creative)
MAX_TOKENS = 30000  # Maximum response length
TOP_P = 0.9

# Language Settings
DEFAULT_LANGUAGE = "ar"  # Arabic
OUTPUT_LANGUAGE = "ar"  # Language for the formatted lesson

# Prompt Templates Directory
PROMPT_TEMPLATE_FILE = "prompts/detailed_guide.txt"
