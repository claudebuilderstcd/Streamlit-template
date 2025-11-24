# 🤖 Streamlit + Claude Template

A simple starter template for building AI applications with Streamlit and Claude AI API.

## What's Included

This template provides:
- ✅ A working chat interface with Claude AI
- ✅ Streamlit web framework setup
- ✅ API key management
- ✅ Clean, beginner-friendly code
- ✅ Ready to customize and extend

## Getting Started

### 1. Prerequisites

Make sure you have Python installed (Python 3.8 or higher recommended).

### 2. Use this template to create your own repository and Create a Virtual Environment

First, click "Use this template" button at the top-right corner to create a new repository, then go to your own repository.

```bash
git clone <your-repo-url>
cd Streamlit-template

python3 -m venv .venv
source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Get Your Claude API Key

1. Go to [console.anthropic.com](https://console.anthropic.com/)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key and copy it

### 5. Set Up Your API Key

1. Copy the example secrets file:
   ```bash
   cp .streamlit/secrets.toml.example .streamlit/secrets.toml
   ```

2. Open `.streamlit/secrets.toml` and add your API key:
   ```toml
   ANTHROPIC_API_KEY = "your-actual-api-key-here"
   ```

   ⚠️ **Important:** Never commit your `secrets.toml` file to git! It's already in `.gitignore`.

### 6. Run the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## How to Customize

### Change Claude's Behavior

Modify the API call in `app.py` to add a system prompt:

```python
with client.messages.stream(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    system="You are a helpful assistant specialized in...",  # Add this line, this is the system prompt you'll give to the AI
    messages=[{"role": m["role"], "content": m["content"]}
             for m in st.session_state.messages],
) as stream:
```

### Add New UI Elements

Streamlit makes it easy to add components. Here are some examples:

```python
# Text input
user_name = st.text_input("Enter your name")

# Slider
temperature = st.slider("Temperature", 0.0, 1.0, 0.7)

# File upload
uploaded_file = st.file_uploader("Choose a file")

# Buttons
if st.button("Click me"):
    st.write("Button clicked!")
```

Check out the [Streamlit documentation](https://docs.streamlit.io/) for more components.

### Use Different Claude Models

You can change the model in the API call:

Please refer to this guide [Choosing the best model to start with](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)

## Project Structure

```
Streamlit-template/
├── app.py                          # Main application file
├── requirements.txt                # Python dependencies
├── .streamlit/
│   ├── secrets.toml.example       # Template for API keys
│   └── secrets.toml               # Your actual API keys (NOT in git)
├── .gitignore                     # Files to exclude from git
└── README.md                      # This file
```

## Troubleshooting

### Python Virtual Environment

- Make sure you created `.venv`
- Check that your Python version is correct (e.g., `python3 -m venv .venv`)
- Activate the virtual environment with `source .venv/bin/activate` (on Windows, use `.venv\Scripts\activate`)
- Install dependencies with `pip install -r requirements.txt`

### "Module not found" errors

Run `pip install -r requirements.txt` again to install dependencies.

### "Please add your ANTHROPIC_API_KEY"

- Make sure you created `.streamlit/secrets.toml` (not just the .example file)
- Check that your API key is correctly pasted with no extra spaces
- The file should contain: `ANTHROPIC_API_KEY = "sk-..."`

### Port already in use

If port 8501 is busy, Streamlit will automatically try the next available port (8502, 8503, etc.)

## Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Anthropic API Documentation](https://docs.anthropic.com/)
- [Claude Model Comparison](https://docs.anthropic.com/en/docs/about-claude/models)

## Need Help?

- Check the code comments in `app.py` for explanations
- Visit [Streamlit Forum](https://discuss.streamlit.io/)
- Ask our on-site volunteers directly or in our [Hackathon Discord Channel](https://discord.gg/5ntWRVzh) 
- Read [Claude API docs](https://docs.anthropic.com/)

## Happy Building! 🚀

Start by modifying `app.py` to build your unique application. Good luck with your hackathon!
