#  LogSense AI – Hybrid Log Classification Engine

LogSense AI is a **hybrid log classification system** that automatically categorizes system logs using a combination of:

* 🔍 Rule-based Regular Expressions (Regex)
* 🧠 Machine Learning (BERT)
* 🤖 Large Language Models (LLMs)

This hybrid approach ensures **high accuracy**, **fallback safety**, and **intelligent classification** even for unseen or complex log messages.

---

## ✨ Features

* Classifies logs based on their **source and message**
* Uses **LLM** for LegacyCRM logs
* Uses **Regex → BERT fallback** for other systems
* Processes logs from **CSV file**
* Generates output CSV with predicted labels
* Modular and extensible design

---

## 🏗 Project Architecture

```
LogSense-AI/
│
├── classify.py               # Main entry point
├── processor_regex.py        # Regex based classifier
├── processor_bert.py         # BERT based classifier
├── processor_LLM.py          # LLM based classifier
├── script.py                 # Optional runner script
├── requirements.txt
│
├── resources/
│   ├── test.csv              # Input logs
│   └── output.csv            # Generated output
│
└── Model/                    # Saved ML models (if any)
```

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone <your-repo-url>
cd LogSense-AI
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

If using Groq or any LLM API:

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

## 📄 Input CSV Format

`resources/test.csv`

| Source        | log_message            |
| ------------- | ---------------------- |
| ModernCRM     | IP 192.168.1.1 blocked |
| BillingSystem | User logged in         |

---

## ▶️ How To Run

```bash
python classify.py
```

---

## 📤 Output

Generated file:

```
resources/output.csv
```

Output Columns:

| Source | log_message | target_label |
| ------ | ----------- | ------------ |

Example:

```
ModernCRM, IP blocked, Security Alert
BillingSystem, User logged in, Authentication Event
```

---

## 🧠 Classification Logic

```
If Source == LegacyCRM:
    → LLM
Else:
    → Regex
        → if no match → BERT
```

---

## 🛠 Technologies Used

* Python 3.10
* Pandas
* Transformers (BERT)
* Regex
* Groq LLM API

---

## 🎯 Use Cases

* SOC log analysis
* IT monitoring
* SIEM preprocessing
* Cybersecurity analytics

---

## 📌 Future Enhancements

* Web dashboard
* Real-time streaming logs
* Model retraining pipeline
* Confidence score per prediction

---

## 👨‍💻 Author

**Harshit Verma** - B.Tech CSE | Invertis University

**LinkedIn**: [https://www.linkedin.com/in/harshit-verma-9b1b512b5](https://www.linkedin.com/in/harshit-verma-9b1b512b5)

---

## ⭐ If you like this project, give it a star!

Happy Coding 🚀
