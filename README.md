# File Integrity Checker

A Python-based cybersecurity project that checks file integrity using the **SHA-256 hashing algorithm**. This application helps identify whether a file has been modified by comparing its current hash value with its previously generated baseline hash.

🌐 **Live Demo:** [File Integrity Checker](https://file-integrity-checker-ncmp9pen4nygpq6akq7dia.streamlit.app/)

💻 **GitHub Repository:** [File Integrity Checker](https://github.com/athirahahmad/file-integrity-checker)

---

## About the Project

File integrity is an important aspect of cybersecurity because unauthorised modifications to files may indicate tampering or unexpected changes.

This project was developed to demonstrate how cryptographic hashing can be used to monitor file integrity. It uses SHA-256 to generate a unique hash value based on the uploaded file's content.

The generated hash is stored as a baseline and can later be compared with the hash of the same file to determine whether its content has changed.

## Features

- **SHA-256 Hash Generation** – Generates SHA-256 hash values for uploaded files.
- **Baseline Creation** – Allows users to generate and download a JSON baseline containing the file's hash.
- **File Integrity Verification** – Compares the current file hash with the previously generated baseline.
- **Modification Detection** – Identifies whether the uploaded file matches its original baseline.
- **Verification Status** – Displays the verification result to help users understand whether the file has been modified.
- **Web-Based Interface** – Provides a simple interface through Streamlit.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| hashlib | SHA-256 hash generation |
| JSON | Storing and downloading baseline hash information |

## How It Works

The application follows these steps:

1. **Upload a File** – Select the file that needs to be checked.
2. **Generate Hash** – The application calculates the file's SHA-256 hash.
3. **Create Baseline** – Generate and download a JSON file containing the baseline hash.
4. **Upload for Verification** – Upload the file that needs to be checked together with its corresponding baseline.
5. **Compare Hash Values** – The application compares the current SHA-256 hash with the stored baseline hash.
6. **Display Result** – The application indicates whether the file matches the original baseline or has been modified.

## Installation and Setup

To run the project locally, follow these steps.

### 1. Clone the Repository

```bash
git clone https://github.com/athirahahmad/file-integrity-checker.git
```

### 2. Navigate to the Project Directory

```bash
cd file-integrity-checker
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## Project Structure

```text
file-integrity-checker/
│
├── app.py
├── requirements.txt
├── README.md
└── ...
```

## Learning Outcomes

Through this project, I gained practical experience in:

- Understanding cryptographic hashing and SHA-256.
- Applying file integrity verification techniques.
- Using Python's `hashlib` module.
- Working with JSON to store baseline information.
- Developing a web-based application using Streamlit.
- Understanding the importance of file integrity in cybersecurity.

## Project Purpose

This project demonstrates a basic approach to file integrity monitoring using cryptographic hashing. It provides practical exposure to a cybersecurity technique used to identify changes in digital files.

**Note:** SHA-256 hashing can detect content changes when compared against a trusted baseline. However, this project is a basic integrity-checking tool and does not independently guarantee that the baseline itself has not been altered.

---

## Author

**Maiathirah Adini Binti Ahmad Rashdan**

- GitHub: [athirahahmad](https://github.com/athirahahmad)
- LinkedIn: [Maiathirah Adini](https://www.linkedin.com/in/maiathirahadini)
- Email: maiathirah501@gmail.com

---

*Developed as part of my personal learning and cybersecurity project portfolio.*
