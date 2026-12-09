
from bioagent_agent.providers.config import ModelConfig
from bioagent_agent.providers.enum import Providers
from langchain_core.language_models.chat_models import BaseChatModel


def create_chat_model(model_config: ModelConfig) -> BaseChatModel:

    provider = model_config.providers

    common_config = {
        "model": model_config.model,
        "temperature": model_config.temperature,
        "top_p": model_config.top_p,
        "max_tokens": model_config.max_tokens,
        "timeout": model_config.timeout,
        "max_retries": model_config.max_retries,
    }

    options = model_config.provider_options

    if provider == Providers.OPENROUTER:
        from langchain_openrouter import ChatOpenRouter

        return ChatOpenRouter(**common_config, **options)

    elif provider == Providers.OPENAI:
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(**common_config, **options)

    elif provider == Providers.ANTHROPIC:
        from langchain_anthropic import ChatAnthropic

        return ChatAnthropic(**common_config, **options)

    elif provider == Providers.GOOGLE:
        from langchain_google_genai import ChatGoogleGenerativeAI

        return ChatGoogleGenerativeAI(**common_config, **options)

    elif provider == Providers.OLLAMA:
        from langchain_ollama import ChatOllama

        return ChatOllama(**common_config, **options)

    elif provider == Providers.VLLM:
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(
            **common_config,
            base_url=options.pop("base_url", "http://localhost:8000/v1"),
            api_key=options.pop("api_key", "EMPTY"),
            **options
        )

    elif provider == Providers.LMSTUDIO:
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(
            **common_config,
            base_url=options.pop("base_url", "http://localhost:1234/v1"),
            api_key=options.pop("api_key", "lm-studio"),
            **options
        )

    raise ValueError(f"Unsupported provider: {provider}")
