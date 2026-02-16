# 💬 Lead Response Assistant (Applied AI Workflow)

An AI-powered Lead Response Assistant that reads a customer enquiry and generates a professional, human-like, client-ready reply.

This project was built as part of an **AI Generalist | Applied AI Builder Assignment**.

---

## 🚀 Objective

The goal of this project is to build an AI workflow that can:

- Understand customer intent
- Generate a helpful and natural reply
- Ask relevant follow-up questions
- Provide safe next steps
- Avoid hallucinations and false promises
- Work on different types of customer enquiries (generalizable)

---

## 🧠 How It Works (Workflow)

### Step 1: Input
User enters a customer enquiry (example: dampness issue, leakage, cracks, etc.)

### Step 2: AI Draft Reply Generation
Gemini AI generates an initial reply in a structured client-friendly format.

### Step 3: Hallucination & Safety Validation
A second AI step reviews the reply and removes:
- false guarantees
- overconfident statements
- assumptions
- hallucinated facts

### Step 4: Final Output
The final reply is displayed as a client-ready response.

---

## 🛠 Tech Stack

- **Python**
- **Streamlit** (UI)
- **Gemini API (google-generativeai)**
- **dotenv** (environment variables)

---

## 📌 Features

✅ Understands customer intent  
✅ Generates professional human-like reply  
✅ Follow-up questions included  
✅ Safe action steps included  
✅ No false promises  
✅ Final reply downloadable as TXT  
✅ Simple UI, easy to use  

---

## 📂 Project Structure

```bash
lead-response-assistant/
│── app.py
│── requirements.txt
│── README.md
│── .env.example
│── .gitignore
