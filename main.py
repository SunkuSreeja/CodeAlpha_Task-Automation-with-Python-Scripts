import re
import os
import csv
from datetime import datetime

# =========================================
# SMART EMAIL EXTRACTOR TOOL
# Developed for CodeAlpha Internship
# =========================================

INPUT_FILE = "sample.txt"
OUTPUT_FILE = "extracted_emails.txt"
CSV_FILE = "emails.csv"

def print_header():
    print("\n" + "=" * 50)
    print("        SMART EMAIL EXTRACTOR TOOL")
    print("=" * 50)

def extract_emails(text):
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(email_pattern, text)

def save_to_text(emails, path):
    with open(path, "w") as file:
        for email in emails:
            file.write(email + "\n")

def save_to_csv(emails, path):
    with open(path, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Email Address"])

        for email in emails:
            writer.writerow([email])

def main():
    print_header()

    try:
        # Current project folder
        current_folder = os.path.dirname(os.path.abspath(__file__))

        input_path = os.path.join(current_folder, INPUT_FILE)
        output_path = os.path.join(current_folder, OUTPUT_FILE)
        csv_path = os.path.join(current_folder, CSV_FILE)

        # Read input file
        with open(input_path, "r") as file:
            content = file.read()

        # Extract emails
        extracted_emails = extract_emails(content)

        # Remove duplicates and sort
        unique_emails = sorted(set(extracted_emails))

        # Save outputs
        save_to_text(unique_emails, output_path)
        save_to_csv(unique_emails, csv_path)

        # Timestamp
        current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        # Display Results
        print("\nEMAIL EXTRACTION COMPLETED SUCCESSFULLY")
        print("-" * 50)

        print(f"Total Emails Found     : {len(extracted_emails)}")
        print(f"Unique Emails Extracted: {len(unique_emails)}")

        print("\nGenerated Files:")
        print(f"TXT File : {OUTPUT_FILE}")
        print(f"CSV File : {CSV_FILE}")

        print(f"\nExecution Time: {current_time}")

        print("\nOutput Folder:")
        print(current_folder)

        print("\nThank you for using Smart Email Extractor Tool.")
        print("=" * 50)

    except FileNotFoundError:
        print("\nERROR: sample.txt file not found!")

    except Exception as error:
        print("\nUnexpected Error Occurred:")
        print(error)

if __name__ == "__main__":
    main()