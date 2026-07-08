# 🤖 SafeX FAQ Chatbot

## 📌 Project Overview

The SafeX FAQ Chatbot is a simple AI-powered chatbot that answers frequently asked questions about SafeX Solutions. It uses Natural Language Processing (NLP) techniques to understand user queries and return the most relevant answer from a predefined FAQ dataset.

This project was developed as part of the SafeX AI/ML Internship Program.

---

## 🎯 Objectives

- Build a small AI/ML prototype.
- Develop an intelligent FAQ chatbot for SafeX Solutions.
- Learn Natural Language Processing (NLP) concepts.
- Provide quick and accurate responses to users.

---

## 🛠 Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- OpenPyXL

---

## 🧠 Machine Learning Approach

The chatbot uses:

- TF-IDF (Term Frequency–Inverse Document Frequency) Vectorization
- Cosine Similarity

These techniques help compare the user's question with stored FAQs and retrieve the most relevant answer.

---

## 📂 Project Structure

```
SafeX-FAQ-Chatbot
│
├── data/
│   └── SafeX_100_FAQ_Dataset.xlsx
│
├── chatbot/
│   ├── preprocess.py
│   ├── model.py
│   └── chatbot.py
│
├── ui/
│   └── app.py
│
├── assets/
│   └── logo.png
│
├── requirements.txt
├── README.md
└── main.py
```

---

## 🚀 Installation

1. Clone the repository

```bash
git clone <repository-link>
```

2. Create a virtual environment

```bash
python -m venv venv
```

3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

4. Install dependencies

```bash
pip install -r requirements.txt
```

5. Run the application

```bash
streamlit run ui/app.py
```

---

## 📊 Dataset

The chatbot uses an Excel dataset containing frequently asked questions and answers related to SafeX Solutions.

Columns include:

- Question
- Alternative Questions
- Answer
- Category
- Keywords

---

## 📈 Future Improvements

- Add multilingual support.
- Future versions will include semantic search using Sentence Transformers and vector embeddings.
- Connect the chatbot to the official SafeX website.
- Add voice input and speech output.
- Deploy the chatbot online.

---

## 👩‍💻 Developed By

Software Engineering Intern

SafeX AI/ML Internship
