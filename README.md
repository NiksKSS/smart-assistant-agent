Here's a professional and informative `README.md` file in English for your AI agent project:

---

# 🤖 Smart Assistant AI Agent

A lightweight, intelligent assistant powered by **CrewAI**, **Tavily Search**, and **Llama 3 (via Ollama)**. This agent intelligently decides whether to answer questions from internal knowledge or perform a web search for up-to-date information.

## ✨ Features

- 🔍 **Dynamic Search Integration**: Uses [Tavily Search](https://tavily.com ) to fetch real-time data when needed (e.g., news, weather, sports).
- 🧠 **Knowledge-Based Answers**: Answers simple queries (math, definitions, general facts) directly using the LLM.
- 🗣️ **Conversational Interface**: Simple CLI interface to ask questions and get instant responses.
- 🛠️ **Local LLM Support**: Powered by **Llama 3** via **Ollama**, running locally for fast and private inference.
- 🚫 **No Unwanted Output**: Carefully crafted prompts prevent AI from outputting internal reasoning steps like `Thought:` or `Action:`.

## 🧰 Technologies Used

- [**CrewAI**](https://www.crewai.com/ ) – Framework for creating autonomous AI agents and tasks.
- [**TavilySearchTool**](https://docs.tavily.com/ ) – AI-native search tool for retrieving current information.
- [**LangChain OpenAI Wrapper**](https://python.langchain.com/ ) – Used to interface with Ollama-hosted models.
- [**Ollama**](https://ollama.com/ ) – Runs `llama3:latest` locally (`http://localhost:11434`).
- Python 3.9+

## 📦 Requirements

Before running the agent, ensure you have the following installed:

- Python 3.9 or higher
- [Ollama](https://ollama.com/download ) with `llama3` model:  
  ```bash
  ollama run llama3
  ```
- Python packages:
  ```bash
  pip install crewai crewai-tools langchain-openai
  ```

## 🔑 API Key Setup

You’ll need a Tavily API key:

1. Get your free API key at [https://app.tavily.com ](https://app.tavily.com )
2. Replace the placeholder "YOUR_TAVILY_API_KEY" key in the code:
   ```python
   api_key="tvly-dev-..."
   ```
   ⚠️ *For production, use environment variables instead.*

## ▶️ How to Run

1. Start Ollama server (in terminal):
   ```bash
   ollama serve
   ```
   (Ensure `llama3` is loaded.)

2. Clone and run the script:
   ```bash
   python agent.py
   ```

3. Ask your question:
   ```
   💬 Ask a question (type 'exit' to quit):
   Question: What is the capital of Japan?
   ```

4. Type `exit` or `quit` to stop.

## 📝 Example Usage

| Question | Behavior |
|--------|----------|
| `What is 25 * 4?` | Answers directly using math reasoning |
| `Who won the 2024 Australian Open?` | Triggers a Tavily search for latest results |
| `Define photosynthesis` | Answers from internal knowledge |
| `What’s the weather in London?` | Searches for current weather data |

## 🛡️ Notes

- The LLM is configured with **low temperature (0.1)** for consistent, focused answers.
- Telemetry is disabled via `os.environ["CREWAI_TELEMETRY"] = "False"`.
- The agent avoids verbose agent-interaction syntax (like `Thought:`, `Action:`) thanks to prompt engineering.
- All outputs are in **clear, concise English**.

## 📂 Future Improvements

- ✅ Add error handling and retry logic
- 🔐 Use `.env` files for API keys
- 💬 Add support for multi-turn conversations
- 🌐 Build a web interface (e.g., with Streamlit or FastAPI)

## 🙌 Acknowledgements

- [CrewAI](https://crewai.com ) – Autonomous agent orchestration
- [Tavily](https://tavily.com ) – Fast, accurate search for AI agents
- [Ollama](https://ollama.com ) – Local LLM serving made easy

---

> 💡 **Tip**: This agent is ideal for building private, offline-capable assistants with selective online lookup ability.

---

