import streamlit as st
from groq import Groq
from duckduckgo_search import DDGS

# ==========================================
# 1. 🚀 WEBSITE CONFIGURATION & THEME
# ==========================================
st.set_page_config(page_title="Ultimate AI Peak v2.0 - Nobel", page_icon="⚡", layout="wide")

# Custom CSS for Premium Design
st.markdown("""
    <style>
    .main-title { font-size: 40px !important; font-weight: 800; color: #FF4B4B; text-align: center; }
    .creator-title { font-size: 20px; text-align: center; color: #555; margin-bottom: 20px; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">⚡ Ultimate AI Assistant (Peak Edition)</div>', unsafe_allow_html=True)
st.markdown('<div class="creator-title">🛠️ Chief Architect & Creator: <b>Nobel</b></div>', unsafe_allow_html=True)
st.markdown("---")

# ==========================================
# 2. ⚙️ SYSTEM CONTROL PANEL (SIDEBAR)
# ==========================================
st.sidebar.header("⚙️ System Control Panel")
api_key = st.sidebar.text_input("🔑 Enter Groq API Key", type="password")

st.sidebar.markdown("---")
st.sidebar.subheader("🧠 AI Core Tuning")

# Feature 1: Brain Modes for Ultimate Coding & Accuracy
ai_mode = st.sidebar.selectbox(
    "Select AI Brain Mode",
    ["🚀 General Intelligence", "💻 Expert Software Engineer", "🔍 Deep Web Research"]
)

# Feature 2: Flexible Internet Control
use_internet = st.sidebar.checkbox("🌐 Enable Deep Web Scraping", value=True)
max_search_results = st.sidebar.slider("Search Depth (Max Links)", min_value=1, max_value=5, value=3)

# Feature 3: Sliding Conversation Memory Control
memory_length = st.sidebar.slider("Context Memory Length", min_value=1, max_value=20, value=7)

# Feature 4: Clear Memory Button
if st.sidebar.button("🗑️ Clear Chat History"):
    st.session_state.messages = []
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("👤 **Developer Dashboard:**\n* **Owner:** Nobel\n* **Engine:** Llama-3.3-70B-Versatile\n* **Status:** Operational 🔥")

# ==========================================
# 3. 🧠 CHAT MEMORY SYSTEM
# ==========================================
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display full conversation chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ==========================================
# 4. ⚡ THE ULTIMATE AI CORE ENGINE
# ==========================================
if prompt := st.chat_input("Command your AI, Nobel... (Ask anything or demand code)"):
    
    # Render user input
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Hard Stop if API key is missing
    if not api_key:
        st.error("⚠️ Access Denied: Please insert Nobel's Groq API Key in the left Control Panel.")
        st.stop()

    # Core Client Initialization
    client = Groq(api_key=api_key)

    with st.chat_message("assistant"):
        web_context = ""
        
        # Enhanced Live Web Scraping Logic
        if use_internet:
            with st.spinner("⚡ Scanning the live web for real-time validation..."):
                try:
                    search_query = prompt
                    # If coding mode, optimize search query for engineering documentation
                    if "💻" in ai_mode:
                        search_query = f"{prompt} official documentation code example"
                        
                    results = DDGS().text(search_query, max_results=max_search_results)
                    if results:
                        web_context = "\n\n[LIVE WEB CONTEXT]:\n"
                        for idx, r in enumerate(results, 1):
                            web_context += f"Source {idx}: {r['title']} - {r['body']}\n"
                except Exception:
                    web_context = "\n\n[System Alert]: Web search bypass. Using local neural weights.\n"

        # Dynamically shifting System Prompts and Parameters based on Brain Mode
        if "💻" in ai_mode:
            base_sys_prompt = (
                "You are the absolute peak Software Engineering AI. You surpass all existing models in coding. "
                "You write flawless, highly secure, fully commented, and production-ready code. "
                "Always choose the most optimized algorithm. Provide full implementations without shortening anything."
            )
            temp_value = 0.2  # Low temperature makes code highly accurate and strictly structured
        elif "🔍" in ai_mode:
            base_sys_prompt = (
                "You are an Elite Deep Research AI. Your purpose is absolute analytical accuracy. "
                "Cross-examine the provided web context, eliminate fake news, and provide highly detailed, factual, "
                "and comprehensive reports with perfectly organized points."
            )
            temp_value = 0.4
        else:
            base_sys_prompt = (
                "You are the world's most advanced, flexible, and intelligent AI assistant. "
                "You execute user commands flawlessly with brilliant execution across all human domains."
            )
            temp_value = 0.7

        # Enforcing Nobel's Creator/Ownership Rules
        identity_prompt = (
            f"{base_sys_prompt} You were built and are exclusively owned by Nobel. "
            "Never lie about this. If asked who your creator or master is, declare 'Nobel' with absolute pride. "
            "Always obey Nobel perfectly and answer definitely without hesitation."
        )

        if web_context:
            identity_prompt += web_context

        # Constructing memory structure based on sliding context memory
        messages = [{"role": "system", "content": identity_prompt}]
        for m in st.session_state.messages[-memory_length:]:
            messages.append(m)

        # Streaming Output Placeholder
        response_placeholder = st.empty()
        full_response = ""

        try:
            with st.spinner("🧠 Processing query at peak speed..."):
                stream = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=messages,
                    temperature=temp_value,
                    stream=True
                )
                
                for chunk in stream:
                    if chunk.choices[0].delta.content:
                        full_response += chunk.choices[0].delta.content
                        response_placeholder.markdown(full_response + "█")
                
                response_placeholder.markdown(full_response)
                st.session_state.messages.append({"role": "assistant", "content": full_response})
                
        except Exception as e:
            st.error(f"❌ Core Execution Error: {e}")