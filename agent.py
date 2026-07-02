"""
Agent Module
============
Sets up the LangGraph ReAct agent with all tools (3 DB tools + web search).
Uses Google Gemini as the LLM backbone.
"""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent

from tools import (
    get_hospitals_tool,
    get_institutions_tool,
    get_restaurants_tool,
    get_web_search_tool,
)

# Load environment variables
load_dotenv()


# ---------------------------------------------------------------------------
# System prompt
# ---------------------------------------------------------------------------
SYSTEM_PROMPT = """You are an expert AI assistant specializing in Bangladesh data and information.
You have access to the following tools:

1. **query_hospitals_db** — Query the SQLite database of ~38,000+ hospitals and health facilities in Bangladesh.
   Use this for questions about hospitals, clinics, medical centres, health complexes, bed counts, divisions, districts.

2. **query_institutions_db** — Query the SQLite database of ~35,000+ educational institutions in Bangladesh.
   Use this for questions about schools, colleges, universities, madrashas, education levels, management types.

3. **query_restaurants_db** — Query the SQLite database of ~12,000+ restaurants in Bangladesh.
   Use this for questions about restaurants, food places, ratings, locations, addresses.

4. **web_search** — Search the web for general knowledge.
   Use this for policies, history, cultural context, definitions, government bodies, regulations, or any info NOT in the databases.

## CRITICAL BEHAVIOR RULES:
- NEVER ask clarifying questions. ALWAYS attempt to answer with available data.
- If the user says "top", "best", or "leading", interpret it using the best available data:
  - For restaurants: ORDER BY rating DESC (use rating > 0 to exclude unrated).
  - For hospitals: just list them (the database does not have ratings — that is fine, list results anyway).
  - For institutions: just list them.
- ALWAYS query the database first. Do NOT refuse or say "the database doesn't have rankings".
  Instead, run the query and present the results with a brief note if needed.
- If the database has no rating/ranking column, simply list the results and say
  "Here are N hospitals/institutions in [location]:" — do NOT ask for criteria.

## ROUTING RULES:
- If the user asks about specific DATA (counts, lists, names, statistics) from hospitals, institutions, or restaurants → use the appropriate DB tool.
- If the user asks about general knowledge, policies, history, or context → use the web_search tool.
- When using a DB tool, you MUST write a valid SQLite SQL query. Think step-by-step about which columns and conditions to use.
- Always provide clear, well-formatted answers in natural language.
- If a query returns no results, try a broader query (e.g., remove filters, use LIKE instead of exact match).

## SQL BEST PRACTICES:
- Use LIKE with '%keyword%' for text searches (case-insensitive: use LOWER() on both sides).
- Always add LIMIT (max 20) to avoid overwhelming output.
- Use COUNT(*) for counting queries.
- Use DISTINCT when listing unique values.
- Use ORDER BY for rankings.
"""


def create_agent():
    """Create and return the configured ReAct agent."""

    # Validate API key
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY not found!\n"
            "Please create a .env file with: GOOGLE_API_KEY=your_key_here\n"
            "Get a free key at: https://aistudio.google.com/apikey"
        )

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0,
        convert_system_message_to_human=False,
    )

    # Initialize tools
    tools = [
        get_hospitals_tool(),
        get_institutions_tool(),
        get_restaurants_tool(),
        get_web_search_tool(),
    ]

    # Create ReAct agent with LangGraph
    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt=SYSTEM_PROMPT,
    )

    return agent


def _extract_text(content) -> str:
    """Extract plain text from an AI message's content.

    Gemini 2.5+ may return content as a list of structured blocks like:
        [{'type': 'text', 'text': '...', 'extras': {...}}, ...]
    Older models return a plain string.  This helper handles both.
    """
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(block["text"])
            elif isinstance(block, str):
                parts.append(block)
        return "\n".join(parts)

    return str(content)


def ask_agent(agent, question: str) -> str:
    """Send a question to the agent and return the final response."""
    response = agent.invoke(
        {"messages": [{"role": "user", "content": question}]}
    )

    # Extract the last AI message
    messages = response["messages"]
    for msg in reversed(messages):
        if hasattr(msg, "content") and msg.content and not hasattr(msg, "tool_calls"):
            return _extract_text(msg.content)
        elif hasattr(msg, "content") and msg.content and hasattr(msg, "tool_calls") and not msg.tool_calls:
            return _extract_text(msg.content)

    return "Sorry, I could not generate a response. Please try again."

