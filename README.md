![Dialectic — AI ARGUMENT LAB](docs/portfolio/cover.svg)

# Dialectic | AI Debate Simulator

[![CI checks](https://github.com/regvedpande/ai-debate-simulator/actions/workflows/ci-checks.yml/badge.svg)](https://github.com/regvedpande/ai-debate-simulator/actions/workflows/ci-checks.yml)

`Python` &nbsp; `Flask` &nbsp; `Gemini API`

A focused argument lab that presents contrasting AI-generated perspectives across three rounds. The Flask UI and command-line interface share the same debate engine.

[Run locally](#run-locally) · [Architecture](#architecture) · [Portfolio](https://github.com/regvedpande)

---

## At a glance

| AI application | What to explore |
| :--- | :--- |
| **Alternating personas** | Context-aware rounds |
| **Tested orchestration** | See the implementation and project-specific notes below. |

## Run locally

```bash
git clone https://github.com/regvedpande/ai-debate-simulator.git
cd ai-debate-simulator
python -m venv .venv
# Activate .venv using your shell's activation command
pip install -r requirements.txt
export GEMINI_API_KEY="your-local-key"
# Optionally set GEMINI_MODEL to an available model ID
python app.py
```

Open http://127.0.0.1:5000. On Windows PowerShell set the API key with `$env:GEMINI_API_KEY = "your-local-key"`. Never commit API keys.

## Architecture

```mermaid
flowchart LR
  UI[Flask form] --> Engine[Debate engine]
  CLI[CLI] --> Engine
  Engine --> Model[Gemini API]
  Model --> Engine
  Engine --> UI
```

- [Debate engine](debate_simulator.py): alternating personas and prior-argument context.
- [Web app](app.py): input checks, safe error messages and rendered results.
- [Tests](test_debate.py): round ordering and missing/invalid input.
- [Interface](templates/index.html): responsive comparison of arguments.

```bash
python -m unittest test_debate.py
```

A Gemini API key and supported model are required for live generation. Responses can be inaccurate and should not be treated as verified facts.

[MIT license](LICENSE)

---

<sub>Regved Pande · [Engineering portfolio](https://github.com/regvedpande)</sub>
