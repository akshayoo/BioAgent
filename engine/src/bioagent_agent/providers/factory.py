
from bioagent_agent.providers.config import ModelConfig
from bioagent_agent.providers.enum import Providers
from langchain_core.language_models.chat_models import BaseChatModel


def create_chat_model(model_config: ModelConfig) -> BaseChatModel:

    provider = model_config.providers
    options = dict(model_config.provider_options)

    if provider == Providers.OPENROUTER:
        from langchain_openrouter import ChatOpenRouter

        return ChatOpenRouter(
            model=model_config.model,
            temperature=model_config.temperature,
            top_p=model_config.top_p,
            max_tokens=model_config.max_tokens,
            timeout=model_config.timeout,
            max_retries=model_config.max_retries,
            **options
        )

    elif provider == Providers.OPENAI:
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(
            model=model_config.model,
            temperature=model_config.temperature,
            max_tokens=model_config.max_tokens,
            timeout=model_config.timeout,
            max_retries=model_config.max_retries,
            **options
        )

    elif provider == Providers.ANTHROPIC:
        from langchain_anthropic import ChatAnthropic

        return ChatAnthropic(
            model=model_config.model,
            temperature=model_config.temperature,
            max_tokens=model_config.max_tokens,
            timeout=model_config.timeout,
            max_retries=model_config.max_retries,
            **options
        )

    elif provider == Providers.GOOGLE:
        from langchain_google_genai import ChatGoogleGenerativeAI

        return ChatGoogleGenerativeAI(
            model=model_config.model,
            temperature=model_config.temperature,
            top_p=model_config.top_p,
            max_output_tokens=model_config.max_tokens,
            timeout=model_config.timeout,
            max_retries=model_config.max_retries,
            **options
        )

    elif provider == Providers.OLLAMA:
        from langchain_ollama import ChatOllama

        return ChatOllama(
            model=model_config.model,
            temperature=model_config.temperature,
            top_p=model_config.top_p,
            num_predict=model_config.max_tokens,
            **options
        )

    elif provider == Providers.VLLM:
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(
            model=model_config.model,
            base_url=options.pop(
                "base_url", "http://localhost:8000/v1"
            ),
            api_key=options.pop("api_key", "EMPTY"),
            temperature=model_config.temperature,
            max_tokens=model_config.max_tokens,
            timeout=model_config.timeout,
            max_retries=model_config.max_retries,
            **options
        )

    elif provider == Providers.LMSTUDIO:
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(
            model=model_config.model,
            base_url=options.pop(
                "base_url", "http://localhost:1234/v1"
            ),
            api_key=options.pop("api_key", "lm-studio"),
            temperature=model_config.temperature,
            max_tokens=model_config.max_tokens,
            timeout=model_config.timeout,
            max_retries=model_config.max_retries,
            **options
        )

    elif provider == Providers.HUGGINGFACE:
        from langchain_huggingface import ChatHuggingFace

        return ChatHuggingFace.from_model_id(
            model_id=model_config.model,
            task="conversational",
            temperature=model_config.temperature,
            **options
        )

    elif provider == Providers.AZURE_OPENAI:
        from langchain_openai import AzureChatOpenAI

        return AzureChatOpenAI(
            azure_deployment=options.pop("azure_deployment"),
            api_version=options.pop("api_version"),
            temperature=model_config.temperature,
            max_tokens=model_config.max_tokens,
            timeout=model_config.timeout,
            max_retries=model_config.max_retries,
            **options
        )

    elif provider == Providers.GROQ:
        from langchain_groq import ChatGroq

        return ChatGroq(
            model=model_config.model,
            temperature=model_config.temperature,
            max_tokens=model_config.max_tokens,
            timeout=model_config.timeout,
            max_retries=model_config.max_retries,
            **options
        )

    elif provider == Providers.MISTRAL:
        from langchain_mistralai import ChatMistralAI

        return ChatMistralAI(
            model=model_config.model,
            temperature=model_config.temperature,
            max_tokens=model_config.max_tokens,
            timeout=model_config.timeout,
            max_retries=model_config.max_retries,
            **options
        )

    elif provider == Providers.COHERE:
        from langchain_cohere import ChatCohere

        return ChatCohere(
            model=model_config.model,
            temperature=model_config.temperature,
            **options
        )

    elif provider == Providers.DEEPSEEK:
        from langchain_deepseek import ChatDeepSeek

        return ChatDeepSeek(
            model=model_config.model,
            temperature=model_config.temperature,
            max_tokens=model_config.max_tokens,
            timeout=model_config.timeout,
            max_retries=model_config.max_retries,
            **options
        )

    elif provider == Providers.AWS_BEDROCK:
        from langchain_aws import ChatBedrock

        return ChatBedrock(
            model_id=model_config.model,
            model_kwargs={
                "temperature": model_config.temperature,
                "top_p": model_config.top_p,
                "max_tokens": model_config.max_tokens,
            },
            **options
        )

    elif provider == Providers.NVIDIA:
        from langchain_nvidia_ai_endpoints import ChatNVIDIA

        return ChatNVIDIA(
            model=model_config.model,
            temperature=model_config.temperature,
            max_tokens=model_config.max_tokens,
            **options
        )

    elif provider == Providers.TOGETHER:
        from langchain_together import ChatTogether

        return ChatTogether(
            model=model_config.model,
            temperature=model_config.temperature,
            max_tokens=model_config.max_tokens,
            **options
        )

    elif provider == Providers.FIREWORKS:
        from langchain_fireworks import ChatFireworks

        return ChatFireworks(
            model=model_config.model,
            temperature=model_config.temperature,
            max_tokens=model_config.max_tokens,
            **options
        )

    raise ValueError(f"Unsupported provider: {provider}")
