# API Key Management

To use the AI Load Balancer, you need to obtain API keys from the various providers. This document listed where to get them and how to store them.

## Where to Get API Keys

| Provider | Purpose | Status | Key URL |
| :--- | :--- | :--- | :--- |
| **OpenAI** | GPT-4, GPT-3.5 | Paid (Prepays) | [platform.openai.com](https://platform.openai.com/api-keys) |
| **Anthropic** | Claude 3.5 Sonnet/Opus | Paid | [console.anthropic.com](https://console.anthropic.com/settings/keys) |
| **Google** | Gemini 1.5 Pro/Flash | Free Tier Available | [aistudio.google.com](https://aistudio.google.com/app/apikey) |
| **Groq** | Llama 3, Mixtral (Fast) | Free Tier Available | [console.groq.com](https://console.groq.com/keys) |
| **Mistral AI** | Mistral Large, Codestral | Paid | [console.mistral.ai](https://console.mistral.ai/api-keys/) |
| **Together AI** | Various Open Models | Paid | [api.together.xyz](https://api.together.xyz/settings/api-keys) |
| **Perplexity** | Sonar (Search) | Paid | [perplexity.ai](https://www.perplexity.ai/settings/api) |
| **OpenRouter** | Aggregator (All models) | Variable | [openrouter.ai](https://openrouter.ai/keys) |

## Storage Strategy

We use a [**.env**](file:///c:/AI%20Project/.env) file for local development. This file is ignored by git to keep your keys secret.

### Setup Instructions

1.  **Add your keys**: Open [`.env`](file:///c:/AI%20Project/.env) and replace the placeholders with your actual API keys.
2.  **Use with Portkey**: When running Portkey via Docker, pass the environment variables:
    ```bash
    docker run --rm -p 8787:8787 --env-file .env portkeyai/gateway:latest
    ```

> [!CAUTION]
> Never commit your `.env` file to version control. Ensure [`.gitignore`](file:///c:/AI%20Project/.gitignore) includes `.env`.

## How to "Reuse" Your Keys

The best way to reuse your keys (and keep your code clean) is to use the **Config Files** I've created in the [`configs/`](file:///c:/AI%20Project/configs) folder.

### 1. The Strategy
Instead of putting keys in your code, you point your code to one of these reusable files:
*   [**`openai-load-balancer.json`**](file:///c:/AI%20Project/configs/openai-load-balancer.json): Uses your two OpenAI keys to share the load.
*   [**`google-load-balancer.json`**](file:///c:/AI%20Project/configs/google-load-balancer.json): Uses your two Google Gemini keys for high-speed balancing.
*   [**`multi-provider-failover.json`**](file:///c:/AI%20Project/configs/multi-provider-failover.json): Uses OpenAI, Anthropic, and Google keys as backups for each other.

### 2. How to use in any application:
When you make an API call to the gateway, you just send the config as a header. 

### 3. Try it out!

I've created a test script called [**`Test-Gateway.ps1`**](file:///c:/AI%20Project/Test-Gateway.ps1) that will automatically try all three configurations for you.

**To run the test:**
1.  **Restart your Gateway** (if it's already running) to load the keys:
    ```powershell
    docker run --rm -p 8787:8787 --env-file .env portkeyai/gateway:latest
    ```
2.  **Run the test script**:
    ```powershell
    .\Test-Gateway.ps1
    ```

The script will send a small request to each configuration and print "Success!" if everything is connected correctly.

## Free Tier Providers (Recommended)

Since you are starting with free APIs, here are the best options:

1.  **Google Gemini**: Very generous free tier for `gemini-flash` and `gemini-pro`.
    *   **Get Key**: [aistudio.google.com](https://aistudio.google.com/app/apikey)
2.  **Groq**: Currently offers free access to fast open-source models (Llama 3, Mixtral).
    *   **Get Key**: [console.groq.com](https://console.groq.com/keys)
3.  **HuggingFace**: Offers a free inference API for some models (rate limited).
    *   **Get Key**: [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

### Reusable Free Configs
*   [**`google-load-balancer.json`**](file:///c:/AI%20Project/configs/google-load-balancer.json): Balances between your Google keys.
*   [**`groq-load-balancer.json`**](file:///c:/AI%20Project/configs/groq-load-balancer.json): Uses Groq for ultra-fast inference.
*   [**`multi-provider-failover.json`**](file:///c:/AI%20Project/configs/multi-provider-failover.json): Tries Google first, then falls back to Groq.
