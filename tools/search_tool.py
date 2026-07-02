"""
Web Search Tool
===============
Uses DuckDuckGo for free web search — no API key required.
Handles general knowledge queries about Bangladesh.
"""

from langchain_community.tools import DuckDuckGoSearchResults
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper


def get_web_search_tool():
    """Create and return a DuckDuckGo web search tool."""
    wrapper = DuckDuckGoSearchAPIWrapper(
        region="bd-en",   # Bangladesh - English
        max_results=5,
    )
    search_tool = DuckDuckGoSearchResults(
        api_wrapper=wrapper,
        name="web_search",
        description=(
            "Use this tool for GENERAL KNOWLEDGE questions that are NOT about "
            "specific data in the Bangladesh databases. Use this for questions about "
            "policies, history, cultural context, definitions, news, government "
            "bodies, regulations, or any information not stored in the hospitals, "
            "institutions, or restaurants databases.\n\n"
            "Examples:\n"
            "- 'What is the healthcare policy of Bangladesh?'\n"
            "- 'What is the role of DGHS in Bangladesh?'\n"
            "- 'History of education system in Bangladesh'\n"
            "- 'Bangladesh food culture'\n\n"
            "Input should be a search query string."
        ),
    )
    return search_tool
