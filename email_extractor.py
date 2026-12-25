"""Task 3: Extract email addresses from a .txt file and save them to another file."""
import re

INPUT_FILE = "input.txt"
OUTPUT_FILE = "emails.txt"
EMAIL_PATTERN = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"


def extract_emails(text):
    """Return unique emails in the order they appear (case-insensitive)."""
    unique = {}
    for email in re.findall(EMAIL_PATTERN, text):
        unique.setdefault(email.lower(), email)
    return list(unique.values())


def main():
    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"Error: '{INPUT_FILE}' not found. Create it in this folder.")
        return

    emails = extract_emails(text)
    if not emails:
        print("No email addresses found.")
        return

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(emails) + "\n")

    print(f"Found {len(emails)} unique email(s):")
    for email in emails:
        print(" -", email)
    print(f"Saved to '{OUTPUT_FILE}'.")


if __name__ == "__main__":
    main()
