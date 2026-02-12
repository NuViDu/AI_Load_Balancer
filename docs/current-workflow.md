# Current Workflow Summary

## 🚀 Active Setup
We are using a **Double-Proxy Architecture** with a **3-Tier Model System** to provide flexible AI access to VS Code.

1.  **Portkey Gateway (Port 8787)**: Handles the actual API communication, load balancing, and failover between providers.
2.  **Smart Proxy (Port 9999)**: Injects tier-specific configuration dynamically and **spoofs model names** to ensure VS Code displays the response correctly.

## ✅ Working Configuration
*   **Free Tier**: Cerebras, Groq, Gemini 2.0 Flash - Ultra-fast, cost-effective.
*   **Premium Tier**: Gemini 2.5 Pro, Claude 3.5 Sonnet - High-quality responses.
*   **Paid Tier**: GPT-4o, Gemini 2.5 Pro - Top-tier performance.
*   **VS Code Extension**: Continue.dev (pointing to `http://localhost:9999/v1`).

## 🛠️ How to make changes
*   **To switch tiers**: Select tier in VS Code Continue dropdown.
*   **To customize tiers**: Edit `configs/free.json`, `configs/premium.json`, or `configs/paid.json`.
*   **To add new keys**: Edit `.env`.
*   **To verify tiers**: Run `python scripts/verify_tiers.py`.

## 💡 Features
*   **Dynamic Tier Switching**: Choose Free/Premium/Paid in VS Code without config changes.
*   **Model Spoofing**: Proxy returns tier name (e.g., "premium") in responses for VS Code compatibility.
*   **Automatic Failover**: Each tier has multiple providers for reliability.
