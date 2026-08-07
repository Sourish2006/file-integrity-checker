# 🛡️ File Integrity Checker

> A Python-based **File Integrity Monitoring (FIM)** tool that uses **SHA-256 hashing** to detect unauthorized modifications in files by comparing their current hash values with a stored baseline.

![Language](https://img.shields.io/badge/Language-Python-blue)
![Field](https://img.shields.io/badge/Field-Cybersecurity-red)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Hashing](https://img.shields.io/badge/Hash-SHA--256-orange)

---

# 📸 Demo

<p align="center">
  <img src="demo.png" width="900">
</p>


---

# ✨ Features

- 🔐 SHA-256 File Hashing
- 📁 Monitor any folder
- 📄 Store baseline hashes in JSON
- 🔍 Detect file modifications
- ⏰ Display scan timestamps
- 🛡️ File Integrity Monitoring (FIM)
- ⚡ Lightweight & Fast
- 🐍 Built with Python

---

# ⚙️ Technologies Used

- Python 3
- hashlib
- json
- os
- datetime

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
├── demo.png
├── README.md
└── .gitignore
```

---

# 🚀 How It Works

### 1️⃣ Enter Folder Path

```
test_folder
```

### 2️⃣ Create Baseline

```
Choice : 1
```

The application calculates SHA-256 hashes for all files and stores them inside

```
file_hashes.json
```

### 3️⃣ Check Integrity

```
Choice : 2
```

The application recalculates every file hash and compares it with the stored baseline.

If hashes match

```
✅ No changes detected.
```

If hashes differ

```
⚠ File Modified!
```

---

# ▶️ Usage

Run the program

```bash
python integrity_checker.py
```

---

# 📷 Sample Output

```text
=========================================
🛡️ File Integrity Checker
=========================================

Enter folder path to monitor:
test_folder

1. Create Baseline
2. Check Integrity
3. Exit

Choice: 1

Baseline created successfully.

Choice: 2

Checking Integrity...

✔ file1.txt

✔ file2.txt

No changes detected.
```

---

# 🧠 Skills Demonstrated

- File Integrity Monitoring (FIM)
- SHA-256 Hashing
- Secure File Verification
- Python Programming
- JSON Handling
- Cybersecurity Fundamentals

---

# 🌍 Real World Applications

- Malware Detection
- Digital Forensics
- Blue Team Operations
- SOC Monitoring
- Incident Response
- System Auditing
- Configuration Integrity

---

# 🔮 Future Improvements

- 📁 Recursive Folder Monitoring
- 📧 Email Alerts
- 📊 HTML Report Generation
- 📄 PDF Report Export
- 🖥️ GUI Version (Tkinter)
- 🔄 Real-Time Monitoring
- 📝 Logging System

---

# 👨‍💻 Author

**Sourish Giri**

B.Sc. IT (Cyber Security)

GitHub: https://github.com/Sourish2006

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.