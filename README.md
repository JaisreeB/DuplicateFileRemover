# 🧹 Duplicate Files Remover

A simple Python script that detects and removes duplicate files from a directory by comparing file content using hashing.

---

## 📌 Features
- Detects duplicate files based on content (not file name)
- Uses efficient hashing (MD5)
- Automatically removes duplicate files
- Lightweight and fast (no external libraries required)

---

## ⚙️ Prerequisites
- Python installed
- Uses built-in modules:
  - `os`
  - `hashlib`

---

## ▶️ How to Run

```bash
python3 duplicatefileremover.py

## Sample Output

(Add your screenshot below)

##How It Works
The script scans all files in the directory.
It generates an MD5 hash for each file.
Files with the same hash are identified as duplicates.
Duplicate files are removed, keeping only one copy.
##Important Note
Duplicate files are permanently deleted.
It is recommended to test the script on sample files before using it on important data.

##Author

Jaisree