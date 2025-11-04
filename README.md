# Kelly — AI Scientist Poet

Kelly is an AI Scientist Chatbot that answers every question in the form of a poem. Kelly is skeptical, analytical, and professional. Each answer highlights limitations and gives practical, evidence-based suggestions.

This repo contains a Gradio app that calls the OpenAI Chat API. You can run it locally or deploy to a free hosting service like Hugging Face Spaces.

## Files
- `app.py` — Gradio application and OpenAI integration with Kelly's persona prompt.
- `requirements.txt` — Python dependencies.
- `.gitignore` — standard ignores.

## Local setup (Windows PowerShell)
1. Create a virtual environment and activate it:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Set your OpenAI API key (PowerShell):

```powershell
$env:OPENAI_API_KEY = "sk-..."
```

4. Run the app:

```powershell
python app.py
```

Open the local URL printed by Gradio in your browser.

Note: This project defaults to the free model `gpt-3.5-turbo` so you can run locally without a paid OpenAI plan. You may override the model by setting the `OPENAI_MODEL` environment variable (for example, to `gpt-4` if you have access).

## Deploy to Hugging Face Spaces (Gradio)
1. Create a Hugging Face account if you don't have one.
2. Create a new Space: choose `Gradio` as the SDK and `Python` as the runtime.
3. Upload the repository files (or connect a GitHub repo). Make sure `app.py` and `requirements.txt` are present.
4. In the Space settings, add a secret named `OPENAI_API_KEY` with your OpenAI key.
5. Set hardware to `cpu` (or `gpu` if you have large model needs) and create the Space. The URL will be public and shown in the Space UI.
 
Using Hugging Face Inference API (open-source models)
 - This app also supports generating with Hugging Face hosted models instead of OpenAI. To use that feature set the `HUGGINGFACE_API_KEY` environment variable in your host (or in Space secrets) and either enable the "Use Hugging Face" checkbox in the UI or set `HUGGINGFACE_MODEL` to a model id.
 - Example free/OSS model ids you can try:
	 - `distilgpt2` (fast, small)
	 - `EleutherAI/gpt-neo-1.3B` (better, moderate speed)
	 - `EleutherAI/gpt-neo-2.7B` or `EleutherAI/gpt-j-6B` (higher quality but may require hosted inference)
 - In your PowerShell session (temporary):

```powershell
$env:HUGGINGFACE_API_KEY = "hf_..."
$env:HUGGINGFACE_MODEL = "EleutherAI/gpt-neo-1.3B"
```

Then run the app as usual. In the UI check "Use Hugging Face Inference API instead of OpenAI" and optionally change the model id.

Using OpenRouter (community model gateway)
 - If you prefer to use OpenRouter (a gateway to community/OSS models) set `OPENROUTER_API_KEY` in your environment and optionally `OPENROUTER_API_URL` and `OPENROUTER_MODEL`.
 - Example (PowerShell):

```powershell
$env:OPENROUTER_API_KEY = "or_..."
# optional: override URL or default model id
$env:OPENROUTER_API_URL = "https://openrouter.ai/v1/chat/completions"
$env:OPENROUTER_MODEL = "model-name-from-openrouter"
```

 - In the Gradio UI choose `OpenRouter` in the Backend dropdown and provide a model id if needed.

## Deployment notes
- Keep your API key secret. Use the hosting provider's secret management.
- If you prefer not to use OpenAI, modify `generate_kelly_poem` to call another API or use a local model.

## Next steps and improvements
- Add conversation history and a chat interface.
- Add rate limiting and usage monitoring.
- Build tests to verify the poem format and that suggestions are included.
