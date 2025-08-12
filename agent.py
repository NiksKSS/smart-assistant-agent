from crewai import Agent, Task, Crew
from crewai_tools import TavilySearchTool
from langchain_openai import ChatOpenAI
import os


os.environ["CREWAI_TELEMETRY"] = "False"


llm = ChatOpenAI(
    model="ollama/llama3:latest",
    base_url="http://localhost:11434/v1",
    api_key="ollama",
    temperature=0.1,
)


search_tool = TavilySearchTool(
    api_key="YOUR_TAVILY_API_KEY",  
    max_results=2
)


agent = Agent(
    role="Smart Assistant",
    goal="Answer questions directly or with search if needed",
    backstory=(
        "You are a direct and accurate assistant. "
        "If the question is simple (math, definition, general knowledge), answer from your knowledge. "
        "If it requires current information (news, events, sports), use the 'Tavily Search' tool with a plain string query. "
        "NEVER pass a dictionary or schema. ALWAYS pass a string like 'query=\"search term\"'. "
        "NEVER say 'Thought:', 'Action:', 'Final Answer:', or 'Observation:'. "
        "Answer clearly and concisely in English."
    ),
    llm=llm,
    tools=[search_tool],
    verbose=True,
    allow_delegation=False
)


def ask_question():
    print("💬 Ask a question (type 'exit' to quit):")
    while True:
        q = input("\nQuestion: ").strip()
        if q.lower() in ["exit", "quit"]:
            print("👋 Goodbye!")
            break
        if not q:
            print("⚠️ Please enter a question.")
            continue

        task = Task(
            description=(
                f"Question: '{q}'\n\n"
                "If this is a simple question (e.g., math, definition), answer directly. "
                "If it needs fresh data (e.g., news, weather), use Tavily Search with a clear string query. "
                "Return only the final answer in English."
            ),
            expected_output="A clear, accurate answer in English, 1–2 sentences.",
            agent=agent,
            tools=[search_tool]
        )

        crew = Crew(
            agents=[agent],
            tasks=[task],
            verbose=True
        )

        try:
            print("🔍 Thinking...")
            result = crew.kickoff()
            answer = result.raw.strip()

            if "Thought:" in answer or "Final Answer:" in answer or "Action:" in answer:
                answer = "❌ Formatting error. Try again."

            print(f"\n✅ FINAL ANSWER:\n{answer}\n")
        except Exception as e:
            print(f"❌ Error: {e}\n")


if __name__ == "__main__":
    ask_question()
