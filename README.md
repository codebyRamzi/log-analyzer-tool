# Log Analyzer Tool

A Python-based Log Analyzer Tool built with Streamlit that helps users parse, analyze, and visualize log files.

---

# Features

- Upload and analyze log files
- Parse structured log entries
- Detect log levels (INFO, WARNING, ERROR, etc.)
- Visualize log statistics
- Streamlit-based interactive dashboard
- Simple and beginner-friendly project structure

---

# Tech Stack

- Python 3.x
- Streamlit
- Pandas
- Matplotlib

---

# Project Structure

```text
Log-Analyzer-Tool/
│
├── analyzer.py
├── app.py
├── log_parser.py
├── visualizer.py
├── streamlit_app.py
├── requirements.txt
├── sample_logs.txt
└── README.md
```

---

# Installation

## 1. Clone the Repository

```bash
git clone [https://github.com/codebyRamzi/Log-Analyzer-Tool.git](https://github.com/codebyRamzi/log-analyzer-tool)
cd Log-Analyzer-Tool
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If Streamlit is not installed:

```bash
pip install streamlit
```

---

# Running the Project

## Run Streamlit App

```bash
streamlit run streamlit_app.py
```

After running the command, open the browser and visit:

```text
http://localhost:8501
```

---

# Important Fix

If you encounter this error:

```text
FileNotFoundError: data/sample_logs.txt
```

Open `streamlit_app.py` and replace:

```python
df = parse_logs("data/sample_logs.txt")
```

with:

```python
df = parse_logs("sample_logs.txt")
```

Then save the file and rerun the application.

---

# Sample Log Format

```text
2025-05-01 10:15:32 INFO User logged in
2025-05-01 10:16:10 WARNING Disk usage high
2025-05-01 10:17:45 ERROR Database connection failed
```

---

# Screenshots

## Streamlit Dashboard

- Displays parsed logs
- Shows log statistics
- Visualizes log distribution

---

# Future Improvements

- Real-time log monitoring
- Advanced filtering options
- Export analysis reports
- Support for multiple log formats
- Machine learning anomaly detection

---

# Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Commit your changes
5. Push to GitHub
6. Create a Pull Request

---

# License

This project is open-source and available under the MIT License.

---

# Author

Ramzi
