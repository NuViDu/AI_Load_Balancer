# AI Smart Proxy (The "Brain")

The **AI Smart Proxy** is a lightweight Python service that sits between VS Code and your Portkey AI Gateway. It enables a **3-tier model system** with zero VS Code configuration changes.

## 🧠 Features

*   **Zero-Config Tier Switching**: Select between Free, Premium, and Paid tiers directly in VS Code without editing any settings.
*   **Instant Updates**: Change models in your `configs/` folder or update keys in `.env`, and it works in VS Code **instantly**.
*   **Model Spoofing (Critical)**: The proxy automatically "spoofs" the model name in the response to match your tier selection (e.g., "free", "premium", "paid"), ensuring 100% compatibility with VS Code extensions like Continue.dev.
*   **Dynamic Config Loading**: Automatically loads the correct configuration file based on the tier you select.
*   **Streaming Optimized**: Forwards token-by-token data with optimized headers to prevent buffering and lag.

## 🛠️ Architecture

`VS Code (free/premium/paid)` → `Smart Proxy (Port 9999)` → `Portkey Gateway (Port 8787)` → `Any Provider`

## 🚀 How to Run

1.  **Dependencies**:
    ```powershell
    & "c:/AI Project/.venv/Scripts/python.exe" -m pip install fastapi uvicorn httpx python-dotenv
    ```

2.  **Start the Proxy**:
    ```powershell
    python "c:/AI Project/proxy/main.py"
    ```

## 📁 Management

*   **Change Tiers**: Select tier in VS Code Continue dropdown (AI Free/Premium/Paid)
*   **Customize Tiers**: Edit `configs/free.json`, `configs/premium.json`, or `configs/paid.json`
*   **Update Keys**: Edit your `.env` file
*   **VS Code Settings**: Just keep pointing to `http://localhost:9999/v1`

See [tier-system.md](tier-system.md) for detailed information about the 3-tier system.
