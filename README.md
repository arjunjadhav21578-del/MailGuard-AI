# 🛡️ MailGuard AI

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red?logo=streamlit)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange?logo=scikitlearn)
![License](https://img.shields.io/badge/License-MIT-green)

### AI-Powered Phishing Email Detection & Security Analysis Platform

Detect phishing emails using Machine Learning and Natural Language Processing (NLP) with an interactive Streamlit dashboard.

</div>

---

# 📌 Overview

MailGuard AI is a cybersecurity-focused web application that analyzes emails and predicts whether they are **Phishing** or **Legitimate** using a trained Machine Learning model.

The application supports both manual email input and multiple file formats while providing a security analysis that includes confidence score, suspicious keyword detection, URL extraction, email statistics, and scan history.

---

# ✨ Features

- 🤖 AI-based phishing email detection
- 📧 Analyze pasted email text
- 📂 Upload email files
  - TXT
  - PDF
  - DOCX
  - EML
- 🎯 Confidence Score
- 🌐 URL Detection
- ⚠️ Suspicious Keyword Detection
- 📊 Email Statistics
- 📜 Scan History
- 🎨 Modern Streamlit Dashboard
- 🛡 Security Recommendations

---

# 🖥️ Application Preview



```markdown
![Dashboard](screenshots/dashboard.png)

![Analyzer](screenshots/analyzer.png)

![Result](screenshots/result.png)
```

---

# 📂 Project Structure

```
MailGuard-AI/
│
├── app.py
├── train.py
├── preprocess.py
├── utils.py
├── file_handler.py
├── styles.css
├── requirements.txt
├── README.md
├── .gitignore
│
├── models/
│   ├── phishing_model.pkl
│   └── vectorizer.pkl
│
├── dataset/
│
└── screenshots/
```

---

# 🧠 Machine Learning Pipeline

1. Dataset Collection
2. Text Preprocessing
3. TF-IDF Vectorization
4. Logistic Regression Classification
5. Prediction
6. Risk Analysis
7. Result Visualization

---

# ⚙️ Technologies Used

| Category | Technology |
|----------|------------|
| Language | Python |
| Framework | Streamlit |
| Machine Learning | Scikit-Learn |
| NLP | TF-IDF Vectorizer |
| Model | Logistic Regression |
| Data Processing | Pandas, NumPy |
| Visualization | Plotly |
| Model Storage | Joblib |

---

# 🚀 Installation

## Clone the Repository

```bash
git clone https://github.com/arjunjadhav21578-del/MailGuard-AI

cd MailGuard-AI
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
streamlit run app.py
```

---

# 📊 Dataset

The model was trained on a phishing email dataset containing legitimate and phishing email samples.

The dataset is preprocessed using:

- Lowercasing
- URL Removal
- HTML Removal
- Stopword Removal
- Lemmatization
- TF-IDF Feature Extraction

---

# 📈 Model Performance

| Metric | Score |
|---------|-------|
| Model | Logistic Regression |
| Accuracy | 98.56% |
| Vectorizer | TF-IDF |

---

# 📷 Supported File Formats

- TXT
- PDF
- DOCX
- EML

---

# 🔮 Future Improvements

- DistilBERT / Transformer Model
- OCR Support for Images
- Batch Email Analysis
- VirusTotal Integration
- Domain Reputation Checking
- Explainable AI (SHAP/LIME)
- User Authentication
- Cloud Deployment

---

# 👨‍💻 Author

**Arjun Jadhav**

B.Tech Computer Science Engineering

MIT ADT University

GitHub: https://github.com/arjunjadhav21578-del

LinkedIn: https://www.linkedin.com/in/arjun-jadhav-bb087a3a6/

---

# ⭐ If you like this project

Give it a ⭐ on GitHub and feel free to contribute!

---

# 📄 License

This project is licensed under the MIT License.