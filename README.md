# Receipt AI Scanner 🧾🤖

A full-stack web application that uses **FastAPI** and **Google Gemini 2.5 Flash** to intelligently extract structured data from receipt images.

### 🚀 [Live Demo](https://intern-ai-receipt-assessment.onrender.com)
*(Note: Uses Render Free Tier; please allow 30-60 seconds for the server to wake up if it's been inactive.)*

---

## ✨ Features
* **Google OAuth 2.0:** Secure user authentication.
* **AI Extraction:** Utilizes Gemini AI to identify Merchant, Date, Total Amount, and Currency from images.
* **Personal History:** Logged-in users can save and view their previous scan history.
* **Interactive UI:** Responsive and modern design built with Tailwind CSS.

## 🛠️ Tech Stack
* **Frontend:** HTML5, Tailwind CSS, JavaScript (ES6+)
* **Backend:** Python, FastAPI, Uvicorn
* **AI Integration:** Google Generative AI (Gemini SDK)
* **Deployment:** Render (Backend/Frontend)

## ⚙️ Setup & Installation
1. **Clone the repo:** `git clone https://github.com/Harish3028/Intern-Ai-Receipt-Assessment.git`
2. **Install dependencies:** `pip install -r requirements.txt`
3. **Set Environment Variables:** Create a `.env` file with your `GEMINI_API_KEY` and `GOOGLE_CLIENT_ID`.
4. **Run locally:** `uvicorn main:app --reload`
