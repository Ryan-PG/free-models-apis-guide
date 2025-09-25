# Free LLM APIs Demo

This repository demonstrates how to use **free or publicly accessible LLM APIs** with Python. It accompanies a YouTube video guide on using free LLM APIs effectively.  

📺 **Watch the video here:** [YouTube Video Link](LINK)

It includes two examples: 

1. **GitHub/DeepSeek API** usage (`github.py`)
2. **OpenRouter + Streamlit** for interactive prompts and image analysis (`openrouter.py`)

---

## Demo 1: GitHub / DeepSeek API

This script shows how to call an LLM hosted via GitHub or DeepSeek:

```bash
python github.py
```

It uses:

* `.env` file to store your API keys and endpoints
* `openai` Python client
* Example question: *“What is the capital of France?”*

You can switch models by updating the `model_name` variable.

---

## Demo 2: OpenRouter + Streamlit

This demo is an interactive web app using **Streamlit**:

```bash
streamlit run openrouter.py
```

Features:

* Input a text prompt or provide an image URL/upload an image.
* Choose between different free models:

  * `x-ai/grok-4-fast:free`
  * `x-ai/grok-4-vision:free`
  * `deepseek/DeepSeek-V3-0324:free`
* Get real-time AI responses directly in the browser.

---

## Setup

1. Clone the repo:

```bash
git clone <repo-url>
cd <repo-folder>
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file with your API credentials:

```env
GITHUB_API_KEY=your_github_api_key
GITHUB_MODELS_BASE_URL=your_github_endpoint
OPENROUTER_API_KEY=your_openrouter_key
OPENROUTER_BASE_URL=your_openrouter_endpoint
```

4. Run either demo as described above.

---

## Resources & Guide

For a curated list of free LLM APIs and guidance, check out this gist:
[Free LLMs APIs Guide](https://ls.ryanheida.com/gist-free-llms-apis-guide)

---

## Notes

* This repo is meant for **educational purposes** and to demonstrate practical usage of free LLM APIs.
* Make sure to handle API rate limits and credentials responsibly.
