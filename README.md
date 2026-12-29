# AI Code Reviewer 🤖

An AI-powered code review assistant built using Python, Streamlit, LangChain and OpenAI.

AI Code Reviewer analyses submitted Python code and provides intelligent feedback to help developers identify potential bugs, improve code quality and write cleaner, more efficient code.

## 🚀 Features

- **Bug Detection:** Identifies potential syntax, runtime and logical issues.
- **Code Review:** Analyses code readability and Python best practices.
- **Security Analysis:** Highlights potential security concerns.
- **Code Optimisation:** Suggests improvements to existing code.
- **AI-Generated Fixes:** Provides corrected code suggestions.
- **Interactive Interface:** Simple web interface built with Streamlit.

## 🛠️ Technology Stack

- Python
- Streamlit
- LangChain
- OpenAI API
- GPT-4o-mini
- Python-dotenv

## 📂 Project Structure

```text
AI-Code-Reviewer/
│
├── app.py
├── ai_code_analyzer.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vinaykaran007/ai-code-reviewer-genai.git
cd ai-code-reviewer-genai
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

Create a `.env` file in the project root directory.

Add your OpenAI API key:

```env
OpenAI_API_Key=your_openai_api_key
```

Never upload your actual API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in your terminal.

## 🔍 How It Works

1. User enters Python source code.
2. Streamlit collects the submitted code.
3. LangChain constructs the review messages.
4. OpenAI GPT-4o-mini analyses the code.
5. The application displays the AI-generated review and suggested corrections.

## 🧪 Example Use Case

Submit Python code containing potential bugs or inefficient logic.

The application generates:

- Bug Report
- Explanation of identified issues
- Suggested Fixed Code

## 🔐 Security

- API credentials are stored locally using environment variables.
- The `.env` file is excluded through `.gitignore`.
- Do not submit confidential source code or secrets to external AI services.

## 👨‍💻 Author

Vinay Karan

AI & Generative AI Developer

## 📌 Project Status

Initial implementation published.

Future improvements may include:
- Multi-language code review.
- Dedicated security analysis.
- Code quality scoring.
- Performance analysis.
- Downloadable review reports.

---

If you find this project useful, consider starring the repository!
