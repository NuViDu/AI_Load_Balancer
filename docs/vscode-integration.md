# Setting up AI in VS Code (Phase 3)

We will use the **Continue.dev** extension, as it is open-source and highly configurable.

## 1. Install Extension
1.  Open VS Code Extensions (`Ctrl+Shift+X`).
2.  Search for **"Continue"**.
3.  Install **Continue - The Open Source AI Code Assistant**.

## 2. Configure It
1.  Once installed, open the Continue chat (click the icon in sidebar).
2.  Click the **Settings (⚙️)** gear icon.
3.  This opens your local `config.yaml`.
4.  **Replace its contents** with the project's [**`continue_config.yaml`**](file:///c:/AI%20Project/continue_config.yaml).

> **Note**: The config uses `provider: openai` but points to `http://localhost:8787/v1`. This is intentional! It tricks the extension into treating your local Gateway like an OpenAI-compatible server.

## 3. Verify
1.  In the Continue chat, ensure "Portkey Gateway (Free Tier)" is selected in the dropdown.
2.  Ask it a question like "efficiency of bubble sort".
3.  It should answer instantly using your free Google/Groq setup!

## 4. Autocomplete
This config also sets up **Groq** for lightning-fast autocomplete as you type!
