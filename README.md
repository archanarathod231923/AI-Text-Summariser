# ✨ AI Text Summariser

An AI-powered Text Summarisation application built using **Python, Streamlit, and Google Gemini API**. It converts long paragraphs and articles into short, clear, and meaningful summaries using Generative AI.

## 🚀 Live Demo

**Try the application here:**

[https://ai-text-summariser-ar.streamlit.app/]

## 📌 Project Overview

AI Text Summariser helps users save time by automatically summarising lengthy text content. Users can paste articles, paragraphs, notes, or other text and generate concise summaries using Google's Gemini AI model.

## ✨ Features

- AI-powered text summarisation.
- Google Gemini API integration.
- Interactive Streamlit user interface.
- Live word counter.
- Character counter.
- Estimated reading time.
- Generate summaries with one click.
- Clear and reset text functionality.
- Error handling for API requests.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **AI Model:** Google Gemini
- **API Integration:** Google GenAI SDK
- **Environment Management:** Python dotenv
- **Version Control:** Git & GitHub

## 📂 Project Structure

```text
AI-Text-Summariser/
│
├── app.py
├── summarizer.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/archanarathod231923/AI-Text-Summariser.git
```

### 2. Navigate to the project directory

```bash
cd AI-Text-Summariser
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API Key

Create a `.env` file in the project directory and add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔐 API Key Security

- The Gemini API key is stored in environment variables.
- The `.env` file is excluded from GitHub using `.gitignore`.
- Never expose your API key publicly.

## 🎯 Project Objective

The objective of this project is to develop a simple and interactive AI-based application that demonstrates the practical use of Large Language Models (LLMs), API integration, and web application development using Streamlit.

## 👩‍💻 Author

**Archana Rathod**

- GitHub: [archanarathod231923](https://github.com/archanarathod231923)

---

⭐ If you find this project useful, consider giving it a star!
