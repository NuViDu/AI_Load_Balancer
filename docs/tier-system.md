# Using the 3-Tier Model System

The AI Smart Proxy supports three tiers of AI models that you can easily switch between in VS Code.

## 🎯 Available Tiers

### AI Free 🆓
**Best for**: Everyday coding, learning, quick questions

**Models**:
1. Cerebras Llama 3.1 8B (Primary)
2. Groq Llama 3.1 8B Instant (Fallback)
3. Google Gemini 2.0 Flash via OpenRouter (Fallback)

**Cost**: Free tier limits apply

### AI Premium ⭐
**Best for**: Complex tasks, detailed explanations, code reviews

**Models**:
1. Google Gemini 2.5 Pro via OpenRouter (Primary)
2. Claude 3.5 Sonnet via OpenRouter (Fallback)
3. Google Gemini 2.0 Flash via OpenRouter (Fallback)

**Cost**: Pay-per-use via OpenRouter

### AI Paid 💎
**Best for**: Production code, critical features, highest quality

**Models**:
1. OpenAI GPT-4o (Primary)
2. Google Gemini 2.5 Pro via OpenRouter (Fallback)
3. Google Gemini 2.0 Flash via OpenRouter (Fallback)

**Cost**: Pay-per-use via OpenAI and OpenRouter

## 🔧 How to Switch Tiers

1. Open the **Continue** chat in VS Code (`Ctrl+L`)
2. Click the model dropdown at the top
3. Select your desired tier:
   - **AI Free**
   - **AI Premium**
   - **AI Paid**

That's it! The Smart Proxy automatically handles everything else.

## ⚙️ How It Works

1. **VS Code** sends a request with the tier name (e.g., `model: "free"`)
2. **Smart Proxy** intercepts the request and loads the corresponding config file (`configs/free.json`)
3. **Smart Proxy** injects your API keys from `.env`
4. **Portkey Gateway** routes to the appropriate provider
5. **Smart Proxy** "spoofs" the model name in the response to match your tier
6. **VS Code** displays the response seamlessly

## 🛠️ Customizing Tiers

To customize which models are in each tier:

1. Edit the config files in `configs/`:
   - `free.json` - Free tier models
   - `premium.json` - Premium tier models
   - `paid.json` - Paid tier models

2. Update the `targets` array with your desired models and providers

3. The changes take effect immediately (no restart needed!)

See [adding-models.md](adding-models.md) for detailed instructions.

## 💡 Tips

- **Free tier** is great for most day-to-day coding
- Switch to **Premium** for complex refactoring or architecture discussions  
- Use **Paid** when you need the absolute best quality
- The proxy automatically handles failover if a provider is down
- All tiers support the same VS Code features (autocomplete, chat, context)
