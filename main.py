"""
Main Entry Point
=================
Interactive CLI for the Multi-Tool AI Agent for Bangladesh.
"""

import sys

# Ensure terminal outputs UTF-8 encoding on Windows to prevent UnicodeEncodeError
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

from agent import create_agent, ask_agent


# ---------------------------------------------------------------------------
# ANSI color helpers (Windows compatible via colorama-style codes)
# ---------------------------------------------------------------------------
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"
DIM = "\033[2m"


def print_banner():
    print(f"""
{CYAN}{BOLD}╔══════════════════════════════════════════════════════════════╗
║       🇧🇩  Multi-Tool AI Agent for Bangladesh  🇧🇩              ║
╠══════════════════════════════════════════════════════════════╣
║  Powered by Google Gemini + LangGraph                       ║
║                                                              ║
║  Available Data:                                             ║
║    🏥  38,000+ Hospitals & Health Facilities                 ║
║    🎓  35,000+ Educational Institutions                      ║
║    🍽️  12,000+ Restaurants                                   ║
║    🌐  Web Search for General Knowledge                      ║
║                                                              ║
║  Type your question or 'quit' to exit.                       ║
╚══════════════════════════════════════════════════════════════╝{RESET}
""")


def main():
    # Enable ANSI colors on Windows
    import os
    os.system("")

    print_banner()

    # Create agent
    print(f"{YELLOW}⏳ Initializing agent...{RESET}")
    try:
        agent = create_agent()
    except ValueError as e:
        print(f"\n{RED}❌ Error: {e}{RESET}")
        sys.exit(1)
    except Exception as e:
        print(f"\n{RED}❌ Failed to initialize agent: {e}{RESET}")
        sys.exit(1)

    print(f"{GREEN}✅ Agent is ready! Ask me anything about Bangladesh.{RESET}\n")

    # Interactive loop
    while True:
        try:
            question = input(f"{BOLD}{CYAN}You: {RESET}").strip()

            if not question:
                continue

            if question.lower() in ("quit", "exit", "q", "bye"):
                print(f"\n{YELLOW}👋 Goodbye! Thank you for using the Bangladesh AI Agent.{RESET}")
                break

            print(f"\n{DIM}🔄 Processing your query...{RESET}\n")

            response = ask_agent(agent, question)

            print(f"{GREEN}{BOLD}🤖 Agent:{RESET}")
            print(f"{response}\n")
            print(f"{DIM}{'─' * 60}{RESET}\n")

        except KeyboardInterrupt:
            print(f"\n\n{YELLOW}👋 Goodbye!{RESET}")
            break
        except Exception as e:
            print(f"\n{RED}❌ Error: {e}{RESET}\n")
            continue


if __name__ == "__main__":
    main()
