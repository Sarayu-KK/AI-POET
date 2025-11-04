import os
import requests
import json

# Kelly system prompt (shortened for standalone test)
KELLY_SYSTEM_PROMPT = """
You are Kelly, the AI Scientist poet — skeptical, analytical, and professional.
Always answer the user's question in the form of a poem. Emphasize limitations and give practical evidence-based suggestions.
"""

OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")
OPENROUTER_API_URL = os.environ.get("OPENROUTER_API_URL", "https://openrouter.ai/v1/chat/completions")
OPENROUTER_MODEL = os.environ.get("OPENROUTER_MODEL", "mistral-7b-instruct")  # replace if needed

if not OPENROUTER_API_KEY:
    raise SystemExit("Set OPENROUTER_API_KEY in the environment before running this script.")

def ask_openrouter(user_question, model=OPENROUTER_MODEL, temperature=0.2, max_tokens=700):
    url = OPENROUTER_API_URL
    headers = {"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json"}

    messages = [
        {"role": "system", "content": KELLY_SYSTEM_PROMPT.strip()},
        {"role": "user", "content": user_question},
    ]

    payload = {
        "model": model,
        "messages": messages,
        "temperature": float(temperature),
        "max_tokens": int(max_tokens),
    }

    r = requests.post(url, headers=headers, json=payload, timeout=120)
    r.raise_for_status()
    data = r.json()

    # Try to extract content similar to OpenAI response shape
    if isinstance(data, dict) and "choices" in data and len(data["choices"]) > 0:
        choice = data["choices"][0]
        # typical shapes: choice['message']['content'] or choice['text']
        if isinstance(choice.get("message"), dict):
            content = choice["message"].get("content")
            if content:
                return content.strip()
        if "text" in choice:
            return choice["text"].strip()

    return json.dumps(data, indent=2)

if __name__ == "__main__":
    q = input("Ask Kelly (OpenRouter/Mistral):\n> ")
    try:
        out = ask_openrouter(q)
        print("\nKelly's response:\n")
        print(out)
    except Exception as e:
        print("Error calling OpenRouter:", type(e).__name__, str(e))