# MINI GPT (Gemini Role-Based Chatbot)

A simple **Role-Based AI Chatbot** built using **Google Gemini API + Python**.

Users select a role (teacher/debugger) and the AI strictly answers only within that role.

If a question is outside the role → it replies:
Out of scope for my role.

---

## Features

✅ Gemini API integration  
✅ Role-based behavior  
✅ Strict scope control  
✅ Chat memory  
✅ Secure API key (.env)  
✅ CLI chatbot  
✅ Lightweight (no ML training required)

---

##  Project Structure

```
MINI_GPT/
│
├── app/
│   ├── main.py        # chatbot entry point
│   ├── llm.py         # Gemini API calls
│   ├── roles.py       # role prompts
│
├── .env              
├── requirements.txt
├── README.md
```

---

## Installation

###  Clone repo
```
git clone <your_repo_url>
cd MINI_GPT
```

###  Create virtual environment
```
python -m venv venv
```

###  Activate

Windows:
```
venv\Scripts\activate
```

Mac/Linux:
```
source venv/bin/activate
```

###  Install dependencies
```
pip install -r requirements.txt
```

---

##  Setup API Key

Create `.env` file in root:

```
GEMINI_API_KEY=your_api_key_here
```

 Never push `.env` to GitHub

Add to `.gitignore`:
```
.env
venv/
__pycache__/
```

---

##  Run Chatbot

```
python -m app.main
```

---

##  Available Roles

###  Teacher
- Explain basics
- Use simple examples
- Teaching related only

###  Debugger
- Fix Python bugs
- Explain errors
- Provide corrected code

---

## Example

```
Choose role: teacher
What is AI?
→ explanation

Fix python code
→ Out of scope for my role
```

---

## Tech Stack

- Python
- Requests
- Python-dotenv
- Google Gemini API

---

## Future Improvements (optional)

- Streamlit UI
- Flask API
- Chat history save
- Multiple roles
- Web version

---

##  Author

Made By Riya Singh
