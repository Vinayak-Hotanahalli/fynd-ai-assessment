# ⭐ Feedback Analysis Project

This repository contains a small project built for learning and demonstration purposes.  
It includes two main parts:

### 🔹 Task 1 – Notebook
A Jupyter Notebook where different prompting approaches were tested to predict star ratings and evaluate LLM response quality.

### 🔹 Task 2 – Streamlit App
A simple feedback system with:
- **User Dashboard:** submit rating + review, get AI-generated reply  
- **Admin Dashboard:** view all reviews, summaries, and recommended actions  

---

## 📦 Project Structure

```text
app/
│
├── 🟦 streamlit_app.py            # Main Streamlit application
├── 🧠 llm_utils.py                # LLM helper utilities
└── 📁 storage.py                  # Local storage + CSV handling

notebooks/
└── 📓 task1_yelp_rating_prompting.ipynb   # Task-1 experimentation notebook

requirements.txt                  # Dependencies list
```

---

## ▶️ Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the Streamlit app:

```bash
streamlit run app/streamlit_app.py
```

---

## 🔑 API Key Setup

Set your Gemini API key before running:

**Mac / Linux:**

```bash
export GEMINI_API_KEY=your_key_here
```

**Windows (PowerShell):**

```powershell
setx GEMINI_API_KEY "your_key_here"
```

## 🌐 Deployment Links

**User Dashboard:**  
https://fynd-ai-assessment-4vmgazmxay6hce9nwmjqji.streamlit.app/

**Admin Dashboard:**  
https://fynd-ai-assessment-4vmgazmxay6hce9nwmjqji.streamlit.app/

---

## ✨ Author
**Vinayak Hotanahalli**
