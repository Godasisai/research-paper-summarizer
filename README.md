# 📄 Research Paper Summarizer

An interactive and intelligent tool built with **LangChain**, **Streamlit**, **Groq (Llama 3.1)**, and **OpenAI** that generates structured, customizable summaries of complex research papers. It supports tailored explanation styles (from beginner-friendly to highly mathematical) and various explanation lengths.

---

## ✨ Features

- **Dynamic Prompt Templates**: Powered by LangChain, the summarization structure is managed as a serialized prompt template (`template.json`).
- **Streamlit Web Interfaces**:
  - **Groq Integration** (`prompt_ui_chatgroq.py`): High-speed inference using `llama-3.1-8b-instant`.
  - **OpenAI Integration** (`prompt_ui_openai.py`): High-quality summaries using OpenAI models.
- **Customizable Output Options**:
  - **Styles**: Beginner-Friendly, Technical, Code-Oriented, and Mathematical.
  - **Lengths**: Short (1-2 paragraphs), Medium (3-5 paragraphs), and Long (detailed explanation).
- **Interactive Console Chatbot** (`chatbot.py`): A CLI-based chatbot with conversational history support via ChatGroq.

---

## 🛠️ Tech Stack

- **Core Framework**: LangChain (for prompts and model chains)
- **UI Framework**: Streamlit (for web dashboards)
- **AI Models**: Groq (Llama-3.1-8b-instant), OpenAI (ChatOpenAI)
- **Environment**: python-dotenv (for API keys management)

---

## 📁 Repository Structure

```text
├── chatbot.py                 # CLI chatbot using Groq
├── prompt_generator.py         # Script to generate and save prompt templates
├── prompt_ui_chatgroq.py      # Streamlit app using Groq LLM
├── prompt_ui_openai.py        # Streamlit app using OpenAI LLM
├── template.json              # Serialized LangChain Prompt Template
├── requirements.txt           # Python project dependencies
└── README.md                  # Project documentation
```

---

## 🚀 Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Godasisai/research-paper-summarizer.git
cd research-paper-summarizer
```

### 2. Install Dependencies

Create a virtual environment (optional but recommended) and install the required Python packages:

```bash
pip install langchain-core langchain-groq langchain-openai streamlit python-dotenv
```

### 3. Configure API Keys

Create a `.env` file in the root directory and add your API keys:

```ini
GROQ_API_KEY=your_groq_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

---

## 💻 How to Run

### 1. Generating / Saving the Prompt Template

If you make modifications to the template in `prompt_generator.py`, update the generated `template.json` by running:

```bash
python prompt_generator.py
```

### 2. Running the Streamlit Web Apps

Start the interactive web dashboard of your choice:

#### For Groq (Llama 3.1):
```bash
streamlit run prompt_ui_chatgroq.py
```

#### For OpenAI:
```bash
streamlit run prompt_ui_openai.py
```

### 3. Running the CLI Chatbot

To chat directly in the console with the Groq assistant:

```bash
python chatbot.py
```
*Type `exit` to end the session.*
