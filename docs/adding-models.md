# Adding New Models (Zero-Config Workflow)

Thanks to the **Smart Proxy**, you never have to touch your VS Code settings again. To add a new model or provider, just follow these two steps:

## Step 1: Add the API Key
Open your [**`.env`**](file:///c:/AI%20Project/.env) file and add the new provider's key.
```bash
ANTHROPIC_API_KEY=sk-ant-xxx...
```

## Step 2: Update the Strategy
Open [**`configs/multi-provider-failover.json`**](file:///c:/AI%20Project/configs/multi-provider-failover.json) and add the new model to your `targets` list.

### Example: Adding Claude 3.5 Sonnet as the Primary
```json
{
    "strategy": { "mode": "fallback" },
    "targets": [
        {
            "provider": "anthropic",
            "api_key": "env.ANTHROPIC_API_KEY",
            "override_params": {
                "model": "claude-3-5-sonnet-latest"
            }
        },
        {
            "provider": "groq",
            "api_key": "env.GROQ_API_KEY",
            "override_params": {
                "model": "llama-3.1-8b-instant"
            }
        }
    ]
}
```

## ✨ What happens next?
*   **Instant Update**: The Smart Proxy reloads your config and `.env` file on **every single request**.
*   **Zero Downtime**: You don't need to restart the Proxy or Docker.
*   **VS Code stays the same**: VS Code still thinks it's talking to "AI Smart Gateway," but it will now receive responses from your new model!

---

## 🛠️ Advanced: Portkey Provider Keywords
When adding models, use these provider strings in your JSON:
*   `openai`
*   `anthropic`
*   `google` (Gemini)
*   `groq`
*   `mistral`
*   `together`
*   `perplexity`
*   `openrouter`
