# Choose a model for the chatbot

Set `IS_FOUNDRY` once in `.env`. You can keep both sets of credentials in that file and switch between them without editing [3_chatbot.py](3_chatbot.py).

## Use Gemini, OpenAI or Claude (`false`)

For Gemini, add these settings to `.env` and replace the example key.

```dotenv
IS_FOUNDRY=false
MODEL_NAME=google_genai:gemini-3.8-flash
GOOGLE_API_KEY=your-google-key
```

To switch providers, change `MODEL_NAME` and supply the matching key.

| Provider | Example `MODEL_NAME` | Key to set in `.env` |
| --- | --- | --- |
| Gemini | `google_genai:gemini-3.8-flash` | `GOOGLE_API_KEY` |
| OpenAI | `openai:gpt-4o-mini` | `OPENAI_API_KEY` |
| Claude | `anthropic:claude-sonnet-4-5` | `ANTHROPIC_API_KEY` |

### How the script picks the key

1. `load_dotenv()` loads the settings from `.env`.
2. The script reads the part of `MODEL_NAME` before the colon. For Gemini, that part is `google_genai`.
3. It looks up `GOOGLE_API_KEY` and passes the full model name and key to `init_chat_model()`.

## Use Azure OpenAI through Foundry (`true`)

```dotenv
IS_FOUNDRY=true
AZURE_AI_DEPLOYMENT=your-deployment-name
AZURE_AI_ENDPOINT=https://your-resource.services.ai.azure.com/openai/v1/
AZURE_AI_API_KEY=your-azure-key
```

Use your Azure deployment name and keep `/openai/v1/` at the end of the endpoint. The script passes these three Azure settings to `AzureAIOpenAIApiChatModel`. It ignores `MODEL_NAME` and the other providers' keys.

## Run the chatbot

With your virtual environment active, install the packages once.

```powershell
python -m pip install -r requirements.txt
```

After each change to `.env`, save the file and run the chatbot again.

```powershell
python 3_chatbot.py
```

Keep real keys in `.env` only. Use [sample.env](sample.env) as a template.
