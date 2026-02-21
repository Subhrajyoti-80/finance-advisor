import streamlit as st
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

# ── Page configuration ──────────────────────────────────────────────────────
st.set_page_config(
    page_title="Personal Finance Advisor",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* ── Global background ── */
    .stApp {
        background-color: #F1F8F1;
    }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1B5E20 0%, #2E7D32 60%, #388E3C 100%);
    }
    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] hr {
        border-color: rgba(255,255,255,0.3);
    }
    [data-testid="stSidebar"] .stButton > button {
        background-color: rgba(255,255,255,0.15);
        color: #FFFFFF !important;
        border: 1px solid rgba(255,255,255,0.4);
        border-radius: 8px;
        width: 100%;
        font-weight: 600;
        transition: background-color 0.2s;
    }
    [data-testid="stSidebar"] .stButton > button:hover {
        background-color: rgba(255,255,255,0.28);
        border-color: rgba(255,255,255,0.7);
    }

    /* ── Main header ── */
    .finance-header {
        background: linear-gradient(135deg, #1B5E20 0%, #2E7D32 100%);
        color: white;
        padding: 22px 28px;
        border-radius: 14px;
        margin-bottom: 24px;
        box-shadow: 0 4px 16px rgba(46,125,50,0.25);
    }
    .finance-header h1 {
        margin: 0 0 6px 0;
        font-size: 1.8rem;
        font-weight: 700;
        color: white !important;
    }
    .finance-header p {
        margin: 0;
        font-size: 0.95rem;
        opacity: 0.88;
        color: white !important;
    }

    /* ── Welcome card (shown when chat is empty) ── */
    .welcome-card {
        background: white;
        border-left: 5px solid #2E7D32;
        border-radius: 12px;
        padding: 28px 32px 16px 32px;
        margin: 16px 0 8px 0;
        box-shadow: 0 2px 12px rgba(0,0,0,0.07);
    }
    .welcome-card h3 {
        color: #1B5E20;
        margin-top: 0;
    }

    /* ── Suggestion buttons (main area only) ── */
    .stMain .stButton > button {
        background-color: #F1F8F1;
        color: #1B5E20;
        border: 1.5px solid #A5D6A7;
        border-radius: 10px;
        padding: 12px 16px;
        font-size: 0.88rem;
        font-weight: 500;
        text-align: left;
        width: 100%;
        height: auto;
        white-space: normal;
        line-height: 1.4;
        transition: all 0.2s ease;
    }
    .stMain .stButton > button:hover {
        background-color: #E8F5E9;
        border-color: #4CAF50;
        color: #1B5E20;
        box-shadow: 0 3px 10px rgba(46,125,50,0.18);
        transform: translateY(-1px);
    }
    .stMain .stButton > button:active {
        transform: translateY(0px);
        box-shadow: none;
    }

    /* ── Chat messages ── */
    [data-testid="stChatMessage"] {
        border-radius: 12px;
        margin-bottom: 6px;
    }
    /* User bubble */
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
        background-color: #E8F5E9;
        border: 1px solid #C8E6C9;
    }
    /* Assistant bubble */
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
        background-color: #FFFFFF;
        border-left: 4px solid #2E7D32;
        border-top: 1px solid #E0E0E0;
        border-right: 1px solid #E0E0E0;
        border-bottom: 1px solid #E0E0E0;
    }

    /* ── Chat input bar ── */
    [data-testid="stChatInput"] {
        border-top: 2px solid #4CAF50;
        padding-top: 10px;
    }
    [data-testid="stChatInput"] textarea {
        border-radius: 10px;
        border: 1.5px solid #A5D6A7;
    }
    [data-testid="stChatInput"] textarea:focus {
        border-color: #2E7D32;
        box-shadow: 0 0 0 2px rgba(46,125,50,0.15);
    }

    /* ── Disclaimer pill ── */
    .disclaimer {
        background: #E8F5E9;
        border: 1px solid #A5D6A7;
        border-radius: 20px;
        padding: 6px 14px;
        font-size: 0.76rem;
        color: #388E3C;
        text-align: center;
        margin-top: 8px;
    }

    /* ── Message counter badge ── */
    .msg-count {
        background: rgba(255,255,255,0.2);
        border-radius: 20px;
        padding: 4px 12px;
        font-size: 0.8rem;
        display: inline-block;
        margin-top: 4px;
    }
</style>
""", unsafe_allow_html=True)

# ── System prompt (same as finance_advisor.py) ───────────────────────────────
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

# ── Anthropic client ─────────────────────────────────────────────────────────
client = Anthropic()

# ── Session state ─────────────────────────────────────────────────────────────
# display_messages: plain text for rendering in the UI
# api_messages: full content blocks (preserves thinking blocks for context)
if "display_messages" not in st.session_state:
    st.session_state.display_messages = []
if "api_messages" not in st.session_state:
    st.session_state.api_messages = []

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 💰 Finance Advisor")
    st.markdown("*Powered by Claude AI*")
    st.markdown("---")

    st.markdown("### About")
    st.markdown(
        "Your AI-powered personal finance advisor. Get professional guidance on managing money, "
        "building wealth, and achieving your financial goals."
    )
    st.markdown("---")

    st.markdown("### Topics I Cover")
    topics = [
        "📊 Budgeting & Expenses",
        "🏦 Saving Strategies",
        "📈 Investing Basics",
        "🏖️ Retirement Planning",
        "💳 Debt Management",
        "🧾 Tax Optimization",
        "🎯 Financial Goal Setting",
    ]
    for topic in topics:
        st.markdown(f"- {topic}")

    st.markdown("---")

    msg_count = len(st.session_state.display_messages)
    st.markdown(f'<div class="msg-count">💬 {msg_count} message{"s" if msg_count != 1 else ""} this session</div>', unsafe_allow_html=True)

    st.markdown("&nbsp;")

    if st.button("🗑️ Clear Conversation"):
        st.session_state.display_messages = []
        st.session_state.api_messages = []
        st.rerun()

    st.markdown("---")
    st.markdown(
        '<div style="font-size:0.75rem; opacity:0.75;">'
        "⚠️ For educational purposes only. Consult a Certified Financial Planner (CFP) "
        "for personalised advice."
        "</div>",
        unsafe_allow_html=True,
    )

# ── Main area ─────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="finance-header">
        <h1>💰 Personal Finance Advisor</h1>
        <p>Professional financial guidance — budgeting, investing, retirement, and beyond.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Prompt source: suggestion buttons or chat input ───────────────────────────
prompt = None

SUGGESTIONS = [
    "📊 How do I build a monthly budget?",
    "🏦 How much should I have in my emergency fund?",
    "📈 What's the difference between ETFs and mutual funds?",
    "🏖️ How do I start saving for retirement?",
    "💳 Should I use the debt snowball or avalanche method?",
    "🎯 How do I set SMART financial goals?",
]

# Welcome card (shown only when conversation is empty)
if not st.session_state.display_messages:
    st.markdown(
        """
        <div class="welcome-card">
            <h3>👋 Welcome! How can I help you today?</h3>
            <p>Ask me anything about your personal finances, or click a question below to get started:</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    col1, col2 = st.columns(2)
    for i, question in enumerate(SUGGESTIONS):
        with col1 if i % 2 == 0 else col2:
            if st.button(question, key=f"suggestion_{i}", use_container_width=True):
                prompt = question

# ── Render conversation history ───────────────────────────────────────────────
for message in st.session_state.display_messages:
    with st.chat_message(message["role"], avatar="🧑" if message["role"] == "user" else "💰"):
        st.markdown(message["content"])

# ── Chat input (overrides suggestion if both somehow active) ─────────────────
if chat_input := st.chat_input("Ask about budgeting, saving, investing, retirement..."):
    prompt = chat_input

# ── Unified prompt processing ─────────────────────────────────────────────────
if prompt:
    # Display user message immediately
    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt)

    # Persist user message to both histories
    st.session_state.display_messages.append({"role": "user", "content": prompt})
    st.session_state.api_messages.append({"role": "user", "content": prompt})

    # Stream assistant response
    with st.chat_message("assistant", avatar="💰"):
        with client.messages.stream(
            model="claude-opus-4-6",
            max_tokens=2048,
            thinking={"type": "adaptive"},
            system=SYSTEM_PROMPT,
            messages=st.session_state.api_messages,
        ) as stream:
            # st.write_stream renders text token-by-token and returns the full string
            response_text = st.write_stream(stream.text_stream)
            final_message = stream.get_final_message()

    # Persist assistant message to both histories
    st.session_state.display_messages.append({"role": "assistant", "content": response_text})
    # Store full content blocks (including thinking) so context is preserved across turns
    st.session_state.api_messages.append({"role": "assistant", "content": final_message.content})

# ── Disclaimer ────────────────────────────────────────────────────────────────
if st.session_state.display_messages:
    st.markdown(
        '<div class="disclaimer">⚠️ This advisor provides educational information only — not personalised financial, legal, or tax advice.</div>',
        unsafe_allow_html=True,
    )
