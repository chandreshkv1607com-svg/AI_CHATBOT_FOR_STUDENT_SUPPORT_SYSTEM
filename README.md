# 🤖 AI Chatbot for Student Support System

## 📌 Project Overview

The **AI Chatbot for Student Support System** is an AI-powered chatbot developed to provide students with quick and convenient support for **college admission-related queries**.

The chatbot uses Google's Generative AI technology to understand student questions and provide helpful responses through a simple and interactive web interface.

## 🎯 Objectives

* Provide instant responses to student admission queries
* Reduce the need for repetitive manual assistance
* Make admission-related information easier to access
* Provide a simple and user-friendly chatbot interface
* Improve the overall student support experience

## ✨ Features

* 🤖 AI-powered chatbot
* 🎓 Student admission support
* 💬 Natural-language conversation
* 📋 Answers to common admission-related questions
* ⚡ Fast responses
* 🖥️ Interactive web interface
* 🔐 Secure API key management using environment variables

## 🛠️ Technologies Used

* **Python** — Programming language
* **Streamlit** — Web application interface
* **Google GenAI** — AI-powered responses
* **python-dotenv** — Environment variable and API key management

## 📁 Project Structure

```text
AI-Chatbot-for-Student-Support/
│
├── app.py
├── chatbot.py
├── requirements.txt
├── README.md
├── .gitignore
└── AI-Chatbot-for-Student-Support.pptx
```

### Files and Their Purpose

| File               | Description                            |
| ------------------ | -------------------------------------- |
| `app.py`           | Main Streamlit application             |
| `chatbot.py`       | Chatbot and Google GenAI functionality |
| `requirements.txt` | Required Python packages               |
| `README.md`        | Project documentation                  |
| `.gitignore`       | Files excluded from GitHub             |
| `.pptx`            | Project presentation                   |

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd AI-Chatbot-for-Student-Support
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## 🔑 API Key Configuration

This project uses **Google GenAI** to generate AI responses.

Create a `.env` file in the project folder and add your API key.

```text
GEMINI_API_KEY=your_api_key_here
```

> **Important:** Never upload your `.env` file to GitHub because it may contain a private API key.

## ▶️ Running the Application

After installing the required packages, run:

```bash
streamlit run app.py
```

The Streamlit application will open in your web browser.

## 📦 Requirements

The project requires the following Python packages:

```text
streamlit
google-genai
python-dotenv
```

These dependencies are also listed in `requirements.txt`.

## 🔮 Future Enhancements

Possible future improvements include:

* 🌐 Support for multiple languages
* 🎤 Voice-based chatbot interaction
* 📅 Admission deadline reminders
* 📄 Automated document guidance
* 🏫 College-specific admission information
* 📱 Improved mobile interface
* 🔗 Integration with college admission portals

## 🎓 Project Information

**Project:** AI Chatbot for Student Support System

**Purpose:** Student Admission Support

**Project Type:** College Project

**Domain:** Artificial Intelligence / Student Support

## 👨‍💻 Developed For

This project has been developed as an educational college project to demonstrate the use of **Artificial Intelligence, Generative AI, and Streamlit** in building a student admission support system.

## 📜 License

This project is created for educational purposes.
