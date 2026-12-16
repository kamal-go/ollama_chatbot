
import streamlit as st
from backend import ask_llm

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Chat Assistant",
    page_icon="🤖",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

    .main {
        background-color: #0E1117;
    }

    .block-container {
        max-width: 850px;
        padding-top: 2rem;
    }

    .title {
        text-align: center;
        font-size: 36px;
        font-weight: 700;
        color: white;
    }

    .subtitle {
        text-align: center;
        color: #9CA3AF;
        font-size: 15px;
        margin-bottom: 30px;
    }

    [data-testid="stChatMessage"] {
        border-radius: 15px;
        padding: 12px;
        margin-bottom: 12px;
    }

    .stChatInput {
        border-radius: 12px;
    }

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("🤖 AI Assistant")

    st.caption("Powered by Ollama")
    st.caption("Designed by KAMAL GOSWAMI")


    st.divider()

    st.subheader("Model Information")

    st.write("**Model:** Qwen 2.5")

    st.write("**Parameters:** 1.5B")

    st.write("**Runtime:** Ollama")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()

    st.caption("Local AI Chat Application")


# ---------------- MAIN HEADER ----------------

st.markdown(
    '<div class="title">AI Chat Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask anything. Your local AI assistant is ready.</div>',
    unsafe_allow_html=True
)


# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ---------------- USER INPUT ----------------

user_input = st.chat_input("Message your AI assistant...")


# ---------------- GENERATE RESPONSE ----------------

if user_input:

    # Display user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("AI is thinking..."):

            try:

                response = ask_llm(user_input)

                st.markdown(response)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": response
                    }
                )

            except Exception as e:

                st.error(f"Something went wrong: {e}")

