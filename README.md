# ⚡ Automated Debugging System with LLMs

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Build](https://img.shields.io/badge/Build-Passing-brightgreen.svg)]()
[![Slack](https://img.shields.io/badge/Slack-Integration-orange.svg)]()

An **AI-powered debugging assistant** that leverages **Large Language Models (LLMs)** to automatically  
detect, debug, test, and resolve issues in codebases. With **Slack and Email integration**, you can interact  
with the system in real-time and receive detailed debugging reports.  

---

## 📂 Project Structure  

```
Code/
├── App/        # Core application orchestration (Slack, Email, LLM threads)
├── Models/     # LLM wrappers: Mapping, Finder, Debugger, Tester
├── Prompts/    # Prompt templates for each LLM
├── Env/        # Configs, secrets, logging
├── Listeners/  # Slack & Email communication interfaces
└── __init__.py
```

---

## 🚀 Features  

- 🔍 **Bug Finder LLM** → Automatically detects bugs in code.  
- 🛠 **Debugger LLM** → Suggests & applies bug fixes.  
- ✅ **Tester LLM** → Runs validation tests on fixes.  
- 🗺 **Mapping LLM** → Maps code dependencies & logic flow.  
- 📡 **Slack & Email Integration** → Real-time interaction & reports.  
- 📜 **Prompt Templates** → Modular, customizable prompts.  
- 📝 **Central Logging** → Debugging pipeline monitoring.  

---

## ⚙️ Getting Started  

### 1️⃣ Clone the repo
```bash
git clone https://github.com/your-username/automated-debugging-llm.git
cd automated-debugging-llm/Code
```

### 2️⃣ Setup environment
```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

pip install -r requirements.txt
```

### 3️⃣ Configure  
- Add your API keys → `Env/.env.secrets`  
- Add shared configs → `Env/.env.common`  

### 4️⃣ Run the application
```bash
python App/app.py
```

---

## 📡 Communication  

- 💬 **Slack** → Real-time debugging, notifications, and task execution.  
- 📧 **Email** → Summarized debugging reports asynchronously.  

---

## 🧩 Tech Stack  

- **Python 3.10+**  
- **LLM APIs** → OpenAI, Anthropic, LLaMA (extensible)  
- **Slack API** & **SMTP/IMAP**  
- **Logging Framework**  

---

## 📈 Roadmap  

- [x] Core LLM Wrappers (Finder, Debugger, Tester, Mapper)  
- [x] Slack & Email Integration  
- [x] Prompt Templates  
- [ ] CI/CD via GitHub Actions  
- [ ] Web Dashboard for Debugging Reports  
- [ ] Multi-LLM Support (OpenAI, LLaMA, Claude, etc.)  

---

## 🤝 Contributing  

Pull requests are welcome! For major changes, please open an issue first to discuss what you’d like to add or improve.  

---

## 📜 License  

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.  
