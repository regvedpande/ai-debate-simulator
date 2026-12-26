"""Gemini debate orchestration shared by the CLI and Flask interface."""
import os
import requests


class DebateError(RuntimeError):
    """A user-facing, credential-safe error."""


def generate_argument(topic, persona, previous_argument=None):
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise DebateError("Set GEMINI_API_KEY to generate a live debate.")
    model = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    prompt = f"Present a reasoned 50–100 word argument as a {persona} about: {topic}"
    if previous_argument:
        prompt += f"\nRespond to the previous argument: {previous_argument}"
    try:
        response = requests.post(
            url,
            headers={"x-goog-api-key": api_key},
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=30,
        )
        response.raise_for_status()
        parts = response.json()["candidates"][0]["content"]["parts"]
        output = " ".join(part["text"] for part in parts if part.get("text"))
        if not output.strip():
            raise DebateError("The model returned no text. Try a different topic.")
        return output
    except requests.RequestException:
        raise DebateError("The model request failed. Check your configuration and try again.") from None
    except (KeyError, IndexError, TypeError, ValueError):
        raise DebateError("The model returned an unexpected response.") from None


def run_debate(topic, rounds=3):
    topic = topic.strip()
    if not topic or len(topic) > 300:
        raise DebateError("Enter a topic between 1 and 300 characters.")
    if not isinstance(rounds, int) or not 1 <= rounds <= 5:
        raise DebateError("Choose between one and five rounds.")
    debate = []
    previous = None
    for _ in range(rounds):
        for speaker, persona in (("Optimist", "confident optimist"), ("Skeptic", "critical skeptic")):
            previous = generate_argument(topic, persona, previous)
            debate.append((speaker, previous))
    return debate


if __name__ == "__main__":
    try:
        for i, (speaker, argument) in enumerate(run_debate(input("Enter a debate topic: "))):
            print(f"\nRound {i // 2 + 1} — {speaker}\n{argument}")
    except DebateError as exc:
        raise SystemExit(str(exc)) from None
