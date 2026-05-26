# Smart Email Extractor Tool

## Developed for CodeAlpha Python Internship

### Overview
Smart Email Extractor Tool is a Python automation project that extracts valid email addresses from text files using Regular Expressions (Regex).

The tool removes duplicate emails, exports results into TXT and CSV formats, and provides clean terminal-based reporting.

---

## Features
- Extracts valid email addresses
- Removes duplicate entries
- Exports emails to TXT file
- Exports emails to CSV file
- Professional terminal output
- Error handling support
- Timestamp logging

---

## Technologies Used
- Python
- Regex
- File Handling
- CSV Module
- Datetime Module

---

## Project Structure

smart-email-extractor/
│
├── main.py
├── sample.txt
├── extracted_emails.txt
├── emails.csv
├── README.md
└── requirements.txt

---

## How to Run

1. Add text data inside `sample.txt`
2. Open terminal
3. Run:

python main.py

---

## Sample Output

==================================================
SMART EMAIL EXTRACTOR TOOL
==================================================

EMAIL EXTRACTION COMPLETED SUCCESSFULLY

Total Emails Found : 4
Unique Emails Extracted: 3

Generated Files:
TXT File : extracted_emails.txt
CSV File : emails.csv

---

## Learning Outcomes
- Automation scripting
- Regex pattern matching
- File handling in Python
- CSV data export
- Error handling

---

## Future Improvements
- GUI Version using Tkinter
- Bulk file scanning
- Email validation scoring
- Database integration