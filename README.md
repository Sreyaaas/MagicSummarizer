A lightweight, system-native AI tool for Windows that summarizes any text you highlight instantly. It runs 100% locally using Ollama, ensuring total privacy.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey)

## ✨ Features

- **Universal Hotkey:** Highlight text anywhere (Browser, PDF, Word) and press `F9`.
- **Native Notifications:** Summaries appear in Windows Toast Notifications (Action Center).
- **Auto-Copy:** The summary is automatically copied to your clipboard.
- **View Full Text:** Click the notification to open the full summary in a temporary text file.
- **Privacy Focused:** Uses a local LLM (`llama3.2:1b`). No data ever leaves your computer.
- **Background Mode:** Runs silently in the system tray (no visible window).

## 🛠️ Prerequisites

1. **Ollama:** You must have [Ollama](https://ollama.com/) installed and running.
2. **The Model:** Pull the lightweight model used by this tool:
   ```bash
   ollama pull llama3.2:1b
   ```

## 🚀 How to Run (Source Code)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/sreyaaas/magic-summarizer.git
   cd magic-summarizer
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the script:**
   ```bash
   python main.py
   ```
   *(Note: Run as Administrator if hotkeys are blocked by Windows)*

## 📦 Building the EXE (For Developers)

To compile this into a standalone `.exe` file, use the "Clean Room" method to keep the file size small.

1. Create a virtual environment:
   ```bash
   python -m venv clean_env
   .\clean_env\Scripts\activate
   ```
2. Install build requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Build:
   ```bash
   pyinstaller --name "MagicSummarizer" --onefile --noconsole --clean main.py
   ```

## 🎮 Usage

| Command | Action |
| :--- | :--- |
| **Highlight + `F9`** | Generate Summary |

## 🛡️ Troubleshooting

- **"False Positive" Virus Warning:** Since this app listens for hotkeys (like a keylogger), Windows Defender may flag it. Add the installation folder to your Windows Security Exclusions.
- **Notification Cut Off:** Windows limits notification text length. Click the notification or the "View Text" button to open the full summary in Notepad.

## 📄 License

This project is licensed under the MIT License.
