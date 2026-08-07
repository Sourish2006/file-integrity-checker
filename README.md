# 🛡️ File Integrity Checker

> A Python-based File Integrity Monitoring (FIM) tool that uses **SHA-256 hashing** to detect unauthorized modifications to files.

![Language](https://img.shields.io/badge/Language-Python-blue)
![Field](https://img.shields.io/badge/Field-Cybersecurity-red)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

# 📸 Screenshot

> *(Replace this image with your own project screenshot.)*

<p align="center">
  <img src="demo.png" width="900">
</p>

---

# ✨ Features

- 🔒 SHA-256 File Hashing
- 📂 Baseline Hash Storage
- ⚡ Detects File Modifications
- 📄 JSON-based Hash Database
- 🛡️ File Integrity Monitoring (FIM)
- 🐍 Lightweight Python Implementation

---

# ⚙️ Technologies Used

- Python 3
- hashlib
- json
- os

---

# 📂 Project Structure

```text
FILE-INTEGRITY-CHECKER/
│
├── test_folder/
│   ├── file1.txt
│   └── file2.txt
│
├── integrity_checker.py
├── file_hashes.json
├── .gitignore
├── README.md
└── demo.png
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/file-integrity-checker.git
```

Go to project folder

```bash
cd file-integrity-checker
```

---

# ▶️ Usage

Run the program

```bash
python integrity_checker.py
```

---

# 📋 Example Output

```text
Scanning files...

✔ file1.txt → No changes detected

⚠ file2.txt → Modified

Scan Completed.
```

---

# 🔐 How It Works

1. Calculates SHA-256 hash for every monitored file.
2. Stores hashes inside `file_hashes.json`.
3. Compares newly generated hashes with stored hashes.
4. Reports modified files.

---

# 🧠 Skills Demonstrated

- File Integrity Monitoring (FIM)
- SHA-256 Hashing
- Python Programming
- JSON Handling
- File Handling
- Cybersecurity Fundamentals

---

# 🎯 Real World Applications

- Malware Detection
- File Tampering Detection
- System Monitoring
- Incident Response
- Security Auditing

---

# 🔮 Future Improvements

- GUI Version
- Recursive Folder Monitoring
- Real-Time Monitoring
- Email Alerts
- Logging System
- Multiple Hash Algorithms
- Export Scan Reports

---

# 👨‍💻 Author

**Sourish Giri**

B.Sc. IT (Cyber Security)

---

# ⭐ Support

If you like this project, don't forget to ⭐ this repository.