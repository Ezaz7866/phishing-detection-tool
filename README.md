# 🔐 Phishing Detection Tool

A web-based phishing detection application built using **Python** and **Flask**.  
It analyzes URLs and determines whether they are **SAFE**, **SUSPICIOUS**, or **PHISHING** using heuristic-based techniques.

🌐 **Live Demo**:  
https://phishing-detection-tool-18w5.onrender.com

---

## 🚀 Features

- 🔍 Detects suspicious URLs
- 🚫 Identifies IP-based URLs
- ⚠️ Detects `@` symbol abuse
- 🏷️ Brand impersonation detection (Google, PayPal, Amazon, etc.)
- ⏳ WHOIS domain age analysis
- 🧠 Risk scoring system
- 🎨 Clean and responsive UI
- ☁️ Deployed on Render

---

## 🛠️ Tech Stack

- **Backend**: Python, Flask  
- **Frontend**: HTML, CSS  
- **Libraries**:
  - flask  
  - python-whois  
- **Deployment**: Render  
- **Version Control**: Git & GitHub  

---

## 📂 Project Structure
phishing-detection-tool/
│
├── app.py # Flask application
├── phishing_logic.py # Core phishing detection logic
├── phishing_detector.py # CLI version (optional)
├── requirements.txt # Dependencies
├── templates/
│ └── index.html # UI template
└── README.md

## 🧪 Example Test Cases

| URL | Result |
|---|---|
| https://google.com | ✅ SAFE |
| http://paypal.com@evil.com | 🚨 PHISHING |
| http://192.168.1.1/login | 🚨 PHISHING |
| http://paypal-login-secure-verify.com | ⚠️ SUSPICIOUS |


 ▶️ Run Locally

```bash
git clone https://github.com/Ezaz7866/phishing-detection-tool.git
cd phishing-detection-tool
pip install -r requirements.txt
python app.py

Open in browser:  http://127.0.0.1:5000

