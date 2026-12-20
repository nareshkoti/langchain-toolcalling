# LangChain Tool Calling

A Python project demonstrating how to implement tool calling (function calling) using **LangChain**, managed with the fast Python package manager **`uv`**.

---

## 📁 Project Structure

Based on the repository layout, here is how the project is organized:

```text
.
├── src/
│   └── langchain_toolcalling/   # Main source code package
├── .gitignore                   # Git ignore rules
├── .python-version              # Python version pinned for the project
├── pyproject.toml               # Project metadata and dependencies
├── uv.lock                      # Locked dependency versions for uv
└── README.md                    # Project documentation
```

---

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Git** (to clone the repository)
- **uv** (Astral's fast Python package and project manager)
  - If you don't have `uv` installed yet, you can install it via:
    - **macOS / Linux:**
      ```bash
      curl -LsSf https://astral.sh/uv/install.sh | sh
      ```
    - **Windows (PowerShell):**
      ```powershell
      powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
      ```
- An API key for your LLM provider (e.g., OpenAI, Anthropic, Google Gemini, etc.) depending on the model configured in `src/langchain_toolcalling`.

---

## 🚀 Step-by-Step Setup & Installation

### 1. Clone the Repository
Open your terminal and clone the repository to your local machine:
```bash
git clone https://github.com/nareshkoti/<your-repo-name>.git
cd <your-repo-name>
```
*(Replace `<your-repo-name>` with the actual name of your GitHub repository.)*

### 2. Sync Dependencies with `uv`
This project uses `uv` along with `pyproject.toml` and `uv.lock` to ensure reproducible environments. `uv` will automatically read `.python-version`, download the required Python version if needed, create a virtual environment (`.venv`), and install all locked dependencies:

```bash
uv sync
```

### 3. Configure Environment Variables
If your tool-calling implementation requires API keys (such as `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, or `GOOGLE_API_KEY`), create a `.env` file in the root directory:

```bash
touch .env
```

Add your required keys inside `.env`:
```env
# Example environment variables (update based on your code)
OPENAI_API_KEY=your_api_key_here
# GOOGLE_API_KEY=your_api_key_here
# ANTHROPIC_API_KEY=your_api_key_here
```

*(Note: Ensure `.env` is listed in your `.gitignore` so you never accidentally commit secrets to GitHub.)*

---

## ▶️ Running the Project

You can execute scripts inside the `uv`-managed virtual environment without manually activating it by using `uv run`:

```bash
# Run the main module/script (adjust filename if needed)
uv run python src/langchain_toolcalling/main.py
```

Alternatively, if you prefer to activate the virtual environment manually:
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  python src/langchain_toolcalling/main.py
  ```
- **Windows:**
  ```powershell
  .venv\Scripts\activate
  python src/langchain_toolcalling/main.py
  ```

---

## 🛠️ Common `uv` Commands

- **Add a new package:**
  ```bash
  uv add <package-name>
  ```
- **Remove a package:**
  ```bash
  uv remove <package-name>
  ```
- **Update lockfile and environment:**
  ```bash
  uv sync
  ```

---

## 🤝 Contributing

1. Fork the repository.
2. Create a new feature branch (`git checkout -b feature/your-feature`).
3. Commit your changes (`git commit -m "Add some feature"`).
4. Push to the branch (`git push origin feature/your-feature`).
5. Open a Pull Request.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE) *(update if using a different license)*.
