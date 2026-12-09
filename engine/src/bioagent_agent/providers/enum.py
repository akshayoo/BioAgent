from enum import Enum


from enum import Enum


class Providers(str, Enum):
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GOOGLE = "google"
    OPENROUTER = "openrouter"
    OLLAMA = "ollama"
    VLLM = "vllm"
    LMSTUDIO = "lmstudio"
    HUGGINGFACE = "huggingface"
    AZURE_OPENAI = "azure_openai"
    GROQ = "groq"
    MISTRAL = "mistral"
    COHERE = "cohere"
    DEEPSEEK = "deepseek"
    AWS_BEDROCK = "aws_bedrock"
    NVIDIA = "nvidia"
    TOGETHER = "together"
    FIREWORKS = "fireworks"
