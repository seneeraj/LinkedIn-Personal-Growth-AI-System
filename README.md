# 🚀 LinkedIn Personal Growth AI System

An AI-powered Streamlit application that transforms your **Resume + LinkedIn profile** into a complete **LinkedIn content growth system**.

This app helps professionals generate:

* 🎯 Niche positioning
* 💡 Viral content ideas
* ✍️ High-performing LinkedIn posts
* 🎠 Carousel content
* 📊 Content quality scoring
* 🧠 Personal branding variations

---

# 🌟 Key Features

## 🔧 Multi-LLM Support (Hybrid AI System)

* 🆓 **Local LLM (Ollama - Mistral)** → Free, offline usage
* 🔑 **User OpenAI API Key** → User-controlled billing
* 🧑‍💻 **Developer Mode** → Uses your API key

---

## 🎯 AI Content Engine

* Resume + LinkedIn analysis
* Automatic niche detection
* Viral hook generation
* Post creation & optimization
* Personal branding tone rewriting

---

## 🎠 Carousel Generator

* Converts posts into **LinkedIn carousel slides**

---

## 📊 Content Quality Scoring

* AI evaluates:

  * Hook strength
  * Clarity
  * Engagement potential

---

## 📥 Download System

* Download posts as `.txt`
* Download carousel content

---

## 📋 Copy-Friendly UI

* One-click copy using formatted code blocks

---

## 🧠 Memory (Session-Based)

* Saves previously generated posts
* View history within the session

---

## 🎨 Premium UI

* Sidebar for inputs
* Main dashboard for outputs
* Tab-based layout:

  * Output
  * Carousel
  * Download
  * History

---

# 🏗️ Project Structure

```
linkedin-growth-ai/
│── app.py              # Main Streamlit app
│── utils.py            # LLM routing + PDF extraction
│── prompts.py          # Prompt templates
│── requirements.txt    # Dependencies
│── .env                # API key (not pushed to GitHub)
│── README.md
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone the Repository

```
git clone https://github.com/your-username/linkedin-growth-ai.git
cd linkedin-growth-ai
```

---

## 2️⃣ Create Virtual Environment

```
python -m venv venv
```

### Activate:

**Windows**

```
venv\Scripts\activate
```

**Mac/Linux**

```
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

## 4️⃣ Setup Environment Variables

Create `.env` file:

```
OPENAI_API_KEY=your_openai_api_key_here
```

---

# 🖥️ Running the Application

```
streamlit run app.py
```

Then open:

```
http://localhost:8501
```

---

# 🧠 Local LLM Setup (Ollama)

## Install Ollama:

👉 https://ollama.com

---

## Run model:

```
ollama run mistral
```

Keep this running while using Local Mode.

---

# 🔄 Application Modes

| Mode                 | Description                 |
| -------------------- | --------------------------- |
| 🆓 Local LLM         | Uses Ollama (offline, free) |
| 🔑 User API Key      | Uses user's OpenAI API      |
| 🧑‍💻 Developer Mode | Uses your API key           |

---

# ⚠️ Important Notes

* Local LLM requires sufficient RAM (recommended 8GB+)
* OpenAI API requires billing enabled
* `.env` file should NOT be uploaded to GitHub

---

# 🛠️ Troubleshooting

## ❌ OpenAI Error (model not found)

👉 Use:

```
gpt-4o-mini
```

---

## ❌ No response from Local LLM

```
ollama serve
```

---

## ❌ Memory Error (Ollama)

* Close background apps
* Restart system
* Use smaller model (e.g. `mistral`)

---

# 🚀 Deployment (Streamlit Cloud)

1. Push code to GitHub
2. Go to Streamlit Cloud
3. Connect repository
4. Add environment variable:

   * `OPENAI_API_KEY`
5. Deploy

---

# 🔮 Future Enhancements

* 📄 PDF formatted downloads
* 🎨 Carousel image generation
* 📊 Engagement prediction
* 🔐 User authentication
* 💳 SaaS monetization (Stripe)
* 🤖 Multi-agent AI system

---

# 💡 Use Cases

* Professionals building LinkedIn presence
* Consultants & freelancers
* Founders & startup advisors
* Career transition into AI / Data Science

---

# 📜 License

MIT License

---

# 🙌 Acknowledgements

* Streamlit
* OpenAI
* Ollama (Local LLM)

---

# 🚀 Final Thought

This is not just a tool.

> 💡 It’s a **Personal AI Growth Engine for LinkedIn**

---

If you found this useful, ⭐ star the repo and share!
