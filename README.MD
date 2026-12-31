### Agentic AI Crash Course using Langgraph

### Setup Instructions
1. Rename sample.env to .env file and add your keys. You can find the instructions on key generation through the YouTube video on codebasics channel
2. Follow YouTube video instructions to install uv, PyCharm pro and other packages


### Local Setup
1. Open the extracted langgraph-crash-course folder in VS Code, then use its terminal.
2. check python versio python --version and its version  must be >= 3.13
3. create python virtual environment python -m venv .venv
4. activate python virtual environment :" .\.venv\Scripts\Activate.ps1"
5. Install all dependencies "pip install -r requirements.txt"
The -r flag tells pip to read the packages from requirements.txt and install them along with their dependencies.
6. verify "pip list"
7.now run any file like "python main.py"
8.
9. for deactivte if needed deactivate command "deactivate"


### UV
uv is a fast Python package and virtual environment manager developed by Astral and written in Rust.
It helps you install Python, manage dependencies, and create virtual environments using a single tool.


### PIP


### Mannualy instal package
1. pip install langgraph langchain python-dotenv
2. Save dependencies pip freeze > requirements.txt
3. 