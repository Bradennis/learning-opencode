"""Quick test script for LiteLLM proxy at 10.234.68.220."""

import os
import litellm

LITELLM_BASE = "http://10.234.68.220/proxy"
API_KEY = os.getenv("LITELLM_API_KEY") or "sk-your-api-key"  # replace or set env var

def list_models():
    """List available models on the LiteLLM proxy."""
    print("=" * 60)
    print("Available Models")
    print("=" * 60)

    import httpx

    client = httpx.Client(base_url=LITELLM_BASE, timeout=10.0)
    resp = client.get("/v1/models", headers={"Authorization": f"Bearer {API_KEY}"})
    resp.raise_for_status()

    data = resp.json()
    models = [m["id"] for m in data.get("data", [])]
    for model in models:
        print(f"  {model}")
    print(f"\nTotal: {len(models)} models\n")


def chat(model: str, prompt: str, stream: bool = False):
    """Send a chat completion request to the proxy."""
    messages = [{"role": "user", "content": prompt}]

    if stream:
        print(f"\nStreaming response from {model}:\n")
        for chunk in litellm.completion(
            model=model,
            messages=messages,
            api_base=LITELLM_BASE,
            api_key=API_KEY,
            stream=True,
        ):
            content = chunk.choices[0].delta.content
            if content:
                print(content, end="", flush=True)
        print("\n")
    else:
        print(f"\nResponse from {model}:\n")
        resp = litellm.completion(
            model=model,
            messages=messages,
            api_base=LITELLM_BASE,
            api_key=API_KEY,
        )
        print(resp.choices[0].message.content, "\n")

        print(f"Tokens used: input={resp.usage.prompt_tokens}, "
              f"output={resp.usage.completion_tokens}, "
              f"total={resp.usage.total_tokens}\n")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--list":
        list_models()
    else:
        # Default demo: list models then call a specific one
        list_models()
        model = os.getenv("MODEL") or "meta-llama/llama-3-1-8b-instruct"
        prompt = os.getenv("PROMPT") or (
            "What is the capital of France? Reply in one sentence."
        )
        print(f"Model: {model}")
        print(f"Prompt: {prompt}")
        chat(model, prompt)