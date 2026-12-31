# Choose a model for 3_chatbot.py

Change `IS_FOUNDRY` in `.env` and run `python 3_chatbot.py`. You can keep both sets of settings in the same file.

## true — Azure OpenAI through Foundry

```dotenv
IS_FOUNDRY=true
AZURE_AI_DEPLOYMENT=your-deployment-name
AZURE_AI_ENDPOINT=https://your-resource.services.ai.azure.com/openai/v1/
AZURE_AI_API_KEY=your-azure-key
```

Use your Azure deployment name and include `/openai/v1/` in the endpoint. The script passes the deployment name, endpoint and Azure key to the Foundry client.

## false — Gemini, OpenAI or Claude directly

```dotenv
IS_FOUNDRY=false
MODEL_NAME=google_genai:gemini-3.8-flash
GOOGLE_API_KEY=your-google-key
```

Pick one model and set its matching key. The script reads the provider before the colon, looks up its key in `.env`, and passes both the model and key to LangChain.

| Provider | MODEL_NAME | Key in .env |
| --- | --- | --- |
| Gemini | `google_genai:gemini-3.8-flash` | `GOOGLE_API_KEY` |
| OpenAI | `openai:gpt-4o-mini` | `OPENAI_API_KEY` |
| Claude | `anthropic:claude-sonnet-4-5` | `ANTHROPIC_API_KEY` |

Keep real keys in `.env` only. Install dependencies with `python -m pip install -r requirements.txt`.
