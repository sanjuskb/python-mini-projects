# 🐍 Python Mini Projects

This repository contains a collection of **beginner-friendly Python mini projects** built to practice working with APIs, files, and external libraries.

Each project focuses on a specific real-world use case and helped me strengthen my Python fundamentals.And also these projects are very helpful in day to day life

---

## 📂 Project Structure

python-mini-projects/
│
├── news app/
│ └── main.py
│
├── pdf merger/
│ ├── main.py
│ ├── Class Notes.pdf
│ ├── gym_roadmap.pdf
│ └── merged-pdf.pdf
│
├── qrcode generator/
│ ├── main.py
│ └── cwh.png
│
└── README.md


---

## 📌 Projects Included

---

## 1️⃣ News Fetcher using NewsAPI

A Python script that fetches **latest news articles**(all over the world) based on user input using NewsAPI.

### 🔧 Features
- Takes topic input from user
- Fetches real-time news
- Displays article titles and URLs
- Uses REST API & JSON parsing

### 🛠 Technologies Used
- Python
- `requests`
- NewsAPI

### ▶ How to Run

cd "news app"
pip install requests
python main.py

---------------------------------------------------------------------------------------------
2️⃣ PDF Merger Tool

A command-line tool to merge multiple PDF files into one.

🔧 Features
User chooses number of PDFs

Merges PDFs in order

Outputs a single merged PDF

🛠 Technologies Used

Python
PyPDF2


▶ How to Run

cd "pdf merger"
pip install PyPDF2
python main.py


📄 Output:
merged-pdf.pdf

---------------------------------------------------------------------------------------------

3️⃣ QR Code Generator
Generates a QR code image for any URL.

🔧 Features
Accepts URL input
Generates QR code

Saves image automatically as .png

🛠 Technologies Used

Python
qrcode

▶ How to Run

cd "qrcode generator"
pip install qrcode[pil]
python main.py

📸 Output:

your_filename.png
🎯 What I Learned
Working with APIs

Handling JSON responses

File operations in Python

Using external Python libraries

Writing clean CLI programs
---------------------------------------------------------------------------------------------


🚀 Future Improvements

Add GUI versions
Improve error handling
Secure API keys using environment variables

👤 Author
Sanju
B.Tech CSE Student

⭐ If you find this repository useful, feel free to star it!