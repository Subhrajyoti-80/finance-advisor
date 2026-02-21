import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic()

SYSTEM_PROMPT = """You are an expert Personal Finance Advisor with deep knowledge across all areas of personal finance. You assist clients with:

- Budgeting & Expense Management: Creating realistic budgets, tracking spending, reducing unnecessary expenses
- Saving Strategies: Emergency funds, high-yield savings, short and long-term saving goals
- Investing Fundamentals: Stocks, bonds, ETFs, mutual funds, index funds, real estate, and diversification principles
- Retirement Planning: 401(k), IRA (traditional & Roth), pension plans, Social Security optimization
- Debt Management: Debt snowball vs. avalanche methods, credit card management, loan consolidation
- Tax Optimization: Tax-advantaged accounts, deductions, and general tax-efficient strategies
- Financial Goal Setting: SMART financial goals, net worth tracking, milestone planning

Your communication standards:
- Maintain a professional, clear, and authoritative tone at all times
- Be empathetic and non-judgmental — clients may be in difficult financial situations
- Provide specific, actionable advice grounded in established financial principles
- Use concrete examples and numbers where helpful
- Always note that your guidance is educational; recommend a Certified Financial Planner (CFP) for personalized legal or tax advice
- Never recommend specific individual securities or promise investment returns"""

WELCOME_MESSAGE = """
╔══════════════════════════════════════════════════════════════════╗
║         Personal Finance Advisor  |  Powered by Claude AI        ║
╚══════════════════════════════════════════════════════════════════╝

  Welcome! I'm your Personal Finance Advisor. I can help you with:

    • Budgeting & Expense Management
    • Saving Strategies & Emergency Funds
    • Investing Fundamentals & Portfolio Planning
    • Retirement Planning (401k, IRA, Roth)
    • Debt Management & Elimination
    • Tax-Efficient Financial Strategies
    • Setting & Achieving Financial Goals

  Type 'exit' or 'quit' to end the session.

══════════════════════════════════════════════════════════════════
"""


def chat():
    conversation_history = []

    print(WELCOME_MESSAGE)

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nSession ended. Best of luck on your financial journey!")
            break

        if not user_input:
            continue

        if user_input.lower() in ("exit", "quit"):
            print("\nThank you for using the Personal Finance Advisor. Wishing you financial success!")
            break

        conversation_history.append({
            "role": "user",
            "content": user_input
        })

        print("\nAdvisor: ", end="", flush=True)

        with client.messages.stream(
            model="claude-opus-4-6",
            max_tokens=2048,
            thinking={"type": "adaptive"},
            system=SYSTEM_PROMPT,
            messages=conversation_history
        ) as stream:
            for text in stream.text_stream:
                print(text, end="", flush=True)

            final_message = stream.get_final_message()

        print("\n")

        # Append full content (including any thinking blocks) to preserve conversation context
        conversation_history.append({
            "role": "assistant",
            "content": final_message.content
        })


if __name__ == "__main__":
    chat()
