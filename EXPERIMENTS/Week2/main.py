
import os
from dotenv import load_dotenv

from llm_client import (
    GeminiProvider,
    OllamaProvider,
    LLMClient
)


def main():

    load_dotenv()

    print("=" * 48)
    print("       PROVIDER-AGNOSTIC LLM CLIENT")
    print("=" * 48)

    provider_name = input(
        "Choose provider (gemini/ollama): "
    ).strip().lower()

    if provider_name == "gemini":

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key or api_key == "PASTE_YOUR_GEMINI_API_KEY_HERE":
            print("Gemini API key not found. Add it to your .env file.")
            return

        model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

        provider = GeminiProvider(api_key, model)

    elif provider_name == "ollama":

        model = os.getenv("OLLAMA_MODEL", "llama3.2")

        provider = OllamaProvider(model)

    else:

        print("Invalid choice. Please enter gemini or ollama.")
        return

    client = LLMClient(provider)

    prompt = input("\nEnter your question: ").strip()

    try:

        answer = client.generate(prompt)

        print("\nLLM Response:")
        print("-" * 48)
        print(answer)

    except Exception as error:

        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
