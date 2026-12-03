
import streamlit as st
from chatbot import get_ai_response
from faq_matcher import find_best_match
from datetime import datetime, timezone, timedelta

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="NOVA | AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# DAILY REQUEST LIMIT
# =====================================================

MAX_DAILY_REQUESTS = 20

IST = timezone(timedelta(hours=5, minutes=30))
today = datetime.now(IST).date().isoformat()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "usage_date" not in st.session_state:
    st.session_state.usage_date = today
    st.session_state.daily_requests = 0

if st.session_state.usage_date != today:
    st.session_state.usage_date = today
    st.session_state.daily_requests = 0

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #090b14;
    --panel: #101525;
    --border: rgba(160, 160, 255, 0.13);
    --text: #f4f3ff;
    --muted: #9298ad;
    --purple: #9b87ff;
    --blue: #64b5ff;
}

.stApp {
    background:
        radial-gradient(
            ellipse at 50% -20%,
            rgba(112, 75, 255, .16),
            transparent 55%
        ),
        var(--bg);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #0e1220;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

.brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 30px;
    font-weight: 700;
    letter-spacing: -1.5px;
    background: linear-gradient(100deg, #c4aaff, #70c5ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.brand-sub {
    color: var(--muted);
    font-size: 12px;
    margin-top: 3px;
}

.side-label {
    color: #777f99;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-top: 30px;
    margin-bottom: 12px;
}

.side-info {
    background: rgba(255,255,255,.035);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 14px;
    color: #aeb5ca;
    font-size: 13px;
    line-height: 2;
}

/* TOP BAR */

.topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border: 1px solid var(--border);
    background: rgba(20, 25, 43, .85);
    border-radius: 16px;
    padding: 17px 22px;
    margin-bottom: 65px;
}

.topbar-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 15px;
    font-weight: 600;
    color: #f4f3ff;
}

.status {
    color: #8ee5bb;
    font-size: 12px;
    background: rgba(69, 211, 145, .09);
    border: 1px solid rgba(69, 211, 145, .2);
    border-radius: 30px;
    padding: 7px 12px;
}

/* HERO */

.hero {
    text-align: center;
    margin: 0 auto 42px auto;
}

.hero-icon {
    width: 70px;
    height: 70px;
    border-radius: 22px;
    margin: 0 auto 24px auto;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 34px;
    color: white;
    background: linear-gradient(135deg, #7558f5, #318edc);
    box-shadow: 0 10px 45px rgba(113, 83, 255, .3);
}

.hero h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(32px, 5vw, 48px);
    font-weight: 700;
    letter-spacing: -2px;
    color: #f4f2ff;
    margin-bottom: 10px;
}

.gradient-text {
    background: linear-gradient(100deg, #b49aff, #70c5ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    color: #939bb1;
    font-size: 15px;
}

/* SUGGESTION CARDS */

.suggestion {
    background: linear-gradient(
        145deg,
        rgba(28, 34, 57, .95),
        rgba(17, 23, 39, .95)
    );
    border: 1px solid var(--border);
    border-radius: 17px;
    padding: 21px;
    min-height: 125px;
    transition: all .2s ease;
}

.suggestion:hover {
    border-color: rgba(160, 135, 255, .55);
    transform: translateY(-3px);
}

.suggestion .emoji {
    font-size: 24px;
    margin-bottom: 12px;
}

.suggestion h4 {
    font-family: 'Space Grotesk', sans-serif;
    color: #e7e5ff;
    font-size: 15px;
    margin: 0 0 8px 0;
}

.suggestion p {
    color: #939bb1;
    font-size: 12px;
    margin: 0;
    line-height: 1.7;
}

.section-label {
    color: #858da4;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 15px;
}

/* CHAT */

[data-testid="stChatMessage"] {
    background: rgba(23, 29, 47, .75);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 17px 19px;
    margin-bottom: 15px;
}

[data-testid="stChatInput"] {
    border: 1px solid rgba(153, 132, 255, .35);
    border-radius: 17px;
    background: #151a2a;
}

[data-testid="stChatInput"]:focus-within {
    border-color: #a18aff;
    box-shadow: 0 0 0 2px rgba(139, 112, 255, .12);
}

/* BUTTONS */

.stButton > button {
    border: 1px solid var(--border);
    background: rgba(255,255,255,.04);
    color: #d9d8ec;
    border-radius: 11px;
    transition: all .2s ease;
}

.stButton > button:hover {
    border-color: #9b87ff;
    color: white;
    background: rgba(133, 105, 255, .12);
}

/* FOOTER */

.footer {
    color: #68718a;
    text-align: center;
    font-size: 11px;
    margin-top: 45px;
    padding-bottom: 15px;
}

hr {
    border-color: var(--border);
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.html("""
    <div class="brand">✦ NOVA</div>
    <div class="brand-sub">YOUR INTELLIGENT AI COMPANION</div>
    <div class="side-label">WORKSPACE</div>
    """)

    if st.button("＋  New conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    if st.button("⌫  Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.html("""
    <div class="side-label">ABOUT NOVA</div>
    <div class="side-info">
        ✦ &nbsp; AI-powered conversations<br>
        ◈ &nbsp; Google Gemini<br>
        ◎ &nbsp; Python + Streamlit<br>
        ⌘ &nbsp; External knowledge retrieval
    </div>
    <div class="side-label">DAILY USAGE</div>
    """)

    used = st.session_state.daily_requests
    remaining = MAX_DAILY_REQUESTS - used

    st.progress(used / MAX_DAILY_REQUESTS)

    st.caption(
        f"{used} / {MAX_DAILY_REQUESTS} requests used today"
    )

    st.caption(
        f"{remaining} requests remaining"
    )

    st.html("""
    <div class="side-label">PROJECT</div>
    """)

    st.caption("CodeAlpha AI Internship")
    st.caption("FAQ Chatbot · Hybrid AI")

    st.divider()

    st.caption("Made with Python and curiosity ✦")

# =====================================================
# TOP BAR
# =====================================================

st.html("""
<div class="topbar">
    <div class="topbar-title">
        ✦ &nbsp; NOVA AI Workspace
    </div>
    <div class="status">
        ● &nbsp; Ready to assist
    </div>
</div>
""")

# =====================================================
# WELCOME SCREEN
# =====================================================

if not st.session_state.messages:

    st.html("""
    <div class="hero">
        <div class="hero-icon">✦</div>
        <h1>
            Ideas begin with
            <span class="gradient-text">a question.</span>
        </h1>
        <p>
            Your intelligent space to explore, understand and create.
        </p>
    </div>
    <div class="section-label">
        EXPLORE WHAT NOVA CAN DO
    </div>
    """)

    col1, col2 = st.columns(2)

    with col1:

        st.html("""
        <div class="suggestion">
            <div class="emoji">◈</div>
            <h4>Learn &amp; Understand</h4>
            <p>
                Break down complex topics into simple explanations.
            </p>
        </div>
        """)

        st.write("")

        st.html("""
        <div class="suggestion">
            <div class="emoji">⌘</div>
            <h4>Code &amp; Create</h4>
            <p>
                Explore programming, logic and technology.
            </p>
        </div>
        """)

    with col2:

        st.html("""
        <div class="suggestion">
            <div class="emoji">◎</div>
            <h4>Discover Knowledge</h4>
            <p>
                Explore science, history and the world around you.
            </p>
        </div>
        """)

        st.write("")

        st.html("""
        <div class="suggestion">
            <div class="emoji">✧</div>
            <h4>Brainstorm Ideas</h4>
            <p>
                Think through projects, plans and creative ideas.
            </p>
        </div>
        """)

# =====================================================
# DISPLAY CHAT HISTORY WITH SOURCE LABELS
# =====================================================

for message in st.session_state.messages:

    avatar = "👤" if message["role"] == "user" else "🤖"

    with st.chat_message(message["role"], avatar=avatar):

        st.markdown(message["content"])

        # Show source label for assistant messages
        if message["role"] == "assistant":

            source = message.get("source")
            similarity = message.get("similarity")

            if source == "FAQ Dataset":

                if similarity is not None:

                    st.caption(
                        f"📚 Source: FAQ Dataset | "
                        f"Match score: {similarity:.2f}"
                    )

                else:

                    st.caption("📚 Source: FAQ Dataset")

            elif source == "Google Gemini":

                st.caption("✨ Source: Google Gemini")

# =====================================================
# CHAT INPUT AND DAILY LIMIT
# =====================================================

prompt = st.chat_input("Ask NOVA anything...")

if prompt:

    if st.session_state.daily_requests >= MAX_DAILY_REQUESTS:

        st.warning(
            "You've reached your daily request limit. "
            "Please try again tomorrow!"
        )

    else:

        # Count one user request
        st.session_state.daily_requests += 1

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)

        with st.chat_message("assistant", avatar="🤖"):

            with st.spinner("NOVA is thinking..."):

                try:

                    # First, search the local FAQ dataset
                    faq_result = find_best_match(prompt)

                    if faq_result:

                        # FAQ match found
                        answer = faq_result["answer"]
                        source = "FAQ Dataset"
                        similarity = faq_result["similarity"]

                    else:

                        # No FAQ match: use Gemini
                        answer = get_ai_response(prompt)
                        source = "Google Gemini"
                        similarity = None

                        if not answer:
                            answer = (
                                "I couldn't generate a response. "
                                "Please try again."
                            )

                    # Display answer source
                    if source == "FAQ Dataset":

                        st.caption(
                            f"📚 Source: {source} | "
                            f"Match score: {similarity:.2f}"
                        )

                    else:

                        st.caption(f"✨ Source: {source}")

                    # Display answer
                    st.markdown(answer)

                    # Save assistant response WITH SOURCE
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "source": source,
                        "similarity": similarity
                    })

                except Exception as error:

                    st.error(
                        "Something went wrong. Please try again."
                    )

                    print("Chatbot error:", error)

        # Update the sidebar counter and refresh chat history
        st.rerun()

# =====================================================
# FOOTER
# =====================================================

st.html("""
<div class="footer">
    NOVA AI &nbsp; · &nbsp; POWERED BY GOOGLE GEMINI
</div>
""")
