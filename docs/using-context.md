# How to Use AI Context in VS Code

Now that your "Smart Proxy" is connected and Context Providers are enabled, you can talk to your AI about your actual code.

## 1. The `@` Menu (The Magic Button)
In the Continue chat box (usually `Ctrl + L`), simply type **`@`**. A dropdown menu will appear showing all available data sources.

## 2. Common Commands

### 📂 Talking to specific files
Type **`@file`** then pick a filename.
*   *Example*: `@file main.py explain how the loop works.`
*   *Tip*: You can add multiple files to one prompt!

### 🌍 Searching the whole project
Type **`@codebase`**. The first time you do this, wait a few seconds for the "Indexing" progress bar at the bottom to finish.
*   *Example*: `@codebase where do we handle the API keys?`
*   *Use this when*: You don't know which file contains the logic you're looking for.

### 📑 Using your open tabs
Type **`@open`**. This automatically includes every file you currently have open in VS Code.
*   *Example*: `@open how do these files interact?`

### 💻 Debugging the terminal
Type **`@terminal`**. This grabs the output of your last command.
*   *Example*: (After a script crashes) `@terminal why did this fail?`

### 🌿 Reviewing your changes
Type **`@diff`**. This shows the AI everything you've changed since your last Git commit.
*   *Example*: `@diff summarize my changes for a commit message.`

---

## 💡 Troubleshooting
*   **"No files found"**: Make sure you have opened a folder in VS Code (`File > Open Folder`).
*   **"Indexing..."**: Codebase search requires indexing. If it feels stuck, try restarting VS Code once.
*   **Slow responses?**: If `@codebase` is slow, remember it's reading your whole project! For fast answers, try sticking to specific `@file` references.
