import os
from dotenv import load_dotenv
from bioagent_agent.providers.config import ModelConfig
from bioagent_agent.providers.enum import Providers
from bioagent_agent.providers.factory import create_chat_model


def agent_inference():

    load_dotenv()

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise ValueError("OPENROUTER_API_KEY is not configured")

    model_config = ModelConfig(
        providers=Providers.OPENROUTER,
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        provider_options={"api_key": api_key}
    )

    model = create_chat_model(model_config)

    while True:
        query = input("User: ").strip()

        if not query:
            print("Ask something")
            continue

        if query.lower() == "exit":
            print("Ending conversation.")
            break

        response = model.invoke(query)

        print(f"Agent: {response.content}")


if __name__ == "__main__":
    agent_inference()
