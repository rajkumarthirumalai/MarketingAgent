# 🤖 Marketing AI Agent

An autonomous, multi-agent marketing pipeline built with **Python** and **Google Gemini 2.5 Flash**. It discovers trending blog topics, researches competitors, writes SEO-optimised blog posts, scores them for brand alignment, and publishes approved posts to GitHub Gist — all with a human-in-the-loop review step.

---

## Architecture

```
topic_area (user input)
       │
       ▼
┌─────────────────┐
│ Trend Discovery │  → 5 trending blog topics (Gemini)
└────────┬────────┘
         │ (user picks topic)
         ▼
┌─────────────────┐
│  Research Agent │  → SEO keywords, gaps, intent (SerpAPI + Gemini)
└────────┬────────┘
         ▼
┌─────────────────┐
│  Writing Agent  │  → Full SEO blog post saved to blog.txt (Gemini)
└────────┬────────┘
         ▼
┌─────────────────┐
│ Branding Agent  │  → Brand alignment score + suggestions (Gemini)
└────────┬────────┘
         │ (human reviews)
         ▼
┌─────────────────┐
│ Publish Agent   │  → Post to public GitHub Gist
└─────────────────┘
```

---

## Setup

### 1. Clone / navigate to the project

```bash
cd /path/to/Marketing-agent
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

```bash
cp .env.example .env
```

Edit `.env` and fill in your keys:

| Variable | Where to get it |
|---|---|
| `GEMINI_API_KEY` | [Google AI Studio](https://aistudio.google.com/app/apikey) |
| `SERPAPI_KEY` | [SerpAPI Dashboard](https://serpapi.com/dashboard) |
| `GITHUB_TOKEN` | [GitHub → Settings → Developer settings → Personal access tokens](https://github.com/settings/tokens) (needs `gist` scope) |

### 5. Run the pipeline

```bash
python main.py
```

---

## File Structure

```
Marketing-agent/
├── agents/
│   ├── __init__.py
│   ├── trend_agent.py      # Trend Discovery Agent
│   ├── research_agent.py   # Competitor Research Agent (SerpAPI + Gemini)
│   ├── writing_agent.py    # SEO Blog Writing Agent
│   ├── branding_agent.py   # Brand Alignment Scoring Agent
│   └── publish_agent.py    # GitHub Gist Publishing Agent
├── config.py               # API keys, model name, brand guidelines
├── pipeline.py             # Pipeline orchestrator
├── main.py                 # Entry point
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Customising Brand Guidelines

Edit the `BRAND_GUIDELINES` constant in `config.py` to match your brand voice.

---

## Notes

- Uses the **`google.genai`** SDK (the modern replacement for the deprecated `google.generativeai`).
- Generated blog posts are saved locally to `blog.txt` before publishing.
- `GITHUB_TOKEN` is optional at startup — you will be prompted for it interactively if missing and you choose to publish.
