import streamlit as st
from anthropic import Anthropic

# Page configuration
st.set_page_config(
    page_title="Claude Builder Hackathon Template",
    page_icon="🤖",
    layout="centered"
)

# Title and welcome message
st.title("🤖 Claude Builder Hackathon Template")
st.markdown("""
Welcome to your Streamlit + Claude starter template! 🎉

This template gives you a working chat interface with Claude AI.
You can use this as a starting point to build your hackathon project.

**Quick tips:**
- Modify the system prompt below to change Claude's behavior
- Add your own UI elements using Streamlit components
- Check the code comments to understand how everything works
""")

st.divider()

# Initialize the Anthropic client
# This will use the API key from your secrets.toml file
try:
    client = Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])
except KeyError:
    st.error("⚠️ Please add your ANTHROPIC_API_KEY to .streamlit/secrets.toml")
    st.info("See README.md for instructions on how to set up your API key.")
    st.stop()

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("What would you like to talk about?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get Claude's response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        # Call Claude API with streaming
        with client.messages.stream(
            model="claude-sonnet-4-20250514",  # Using Claude Sonnet 4
            max_tokens=1024,
            messages=[{"role": m["role"], "content": m["content"]}
                     for m in st.session_state.messages],
        ) as stream:
            for text in stream.text_stream:
                full_response += text
                message_placeholder.markdown(full_response + "▌")

        message_placeholder.markdown(full_response)

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})

# Sidebar with helpful information
with st.sidebar:
    st.header("ℹ️ About")
    st.markdown("""
    This is a simple template to help you get started with:
    - **Streamlit** for the web interface
    - **Claude AI** for intelligent responses

    **Current Model:** Claude Sonnet 4

    **To customize:**
    1. Modify the prompts and messages
    2. Add new Streamlit components
    3. Change the model or parameters
    4. Build something amazing! 🚀
    """)

    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
