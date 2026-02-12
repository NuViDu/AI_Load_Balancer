# AI Load Balancer Foundation

**Purpose**: Foundation for load balancing AI requests to multiple LLM providers for use by VS Code AI agents and other development projects.

## 🚀 Quick Start

1.  **Start Gateway**: `docker run --rm -p 8787:8787 --env-file .env portkeyai/gateway:latest`
2.  **Start Proxy**: `python "c:/AI Project/proxy/main.py"`
3.  **VS Code**: Select your tier (**AI Free**, **AI Premium**, or **AI Paid**) and start coding!

## 🎯 3-Tier Model System

Choose your AI tier directly from VS Code's Continue extension:

- **AI Free** 🆓: Fast, cost-effective models (Cerebras, Groq, Gemini 2.0 Flash)
- **AI Premium** ⭐: High-quality models (Gemini 2.5 Pro, Claude 3.5 Sonnet)
- **AI Paid** 💎: Top-tier performance (GPT-4o, Gemini 2.5 Pro)

Each tier automatically handles failover between multiple providers for maximum reliability.

## 📁 Project Structure
 
 ```
 AI Project/
 ├── configs/                   # Tier configurations (free, premium, paid)
 ├── proxy/                     # Smart Proxy (Dynamic tier selection)
 │   └── main.py                # Model spoofing & config injection
 ├── scripts/                   # Helper scripts
 ├── vscode/                    # VS Code settings reference
 ├── docs/                      # Full documentation
 ├── docker-compose.yml         # 🐳 One-command startup
 ├── Dockerfile                 # Container build config
 ├── requirements.txt           # Python dependencies
 ├── README.md                  # This file
 ├── .env                       # API Keys (GitIgnored)
 └── .gitignore                 # Git exclusions
 ```

## 📖 Key Documentation
*   [**Docker Deployment**](docs/docker-deployment.md): Container setup and deployment.
*   [**Smart Proxy Guide**](docs/smart-proxy.md): How the tier system works.
*   [**VS Code Integration**](docs/vscode-integration.md): Setup instructions.
*   [**API Key Management**](docs/api-keys.md): How to add more providers.
*   [**Adding Models**](docs/adding-models.md): How to customize tiers.

## ✅ Current Status
- [x] 🐳 Docker containerization with one-command startup
- [x] Portkey-AI Gateway integrated
- [x] AI providers configured (OpenAI, Google, Groq, Cerebras, OpenRouter)
- [x] 3-tier system with dynamic switching (Free, Premium, Paid)
- [x] Model spoofing for VS Code compatibility
- [x] VS Code integration via Continue extension

## 🔗 Resources
- [Portkey-AI Gateway](https://github.com/Portkey-AI/gateway)
- [Portkey Documentation](https://portkey.ai/docs)
- [Continue Extension](https://continue.dev)
