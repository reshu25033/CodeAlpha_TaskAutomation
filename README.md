
# Email Extractor (CodeAlpha Task 3)

A Python script that automates collecting email addresses from a text file. It was built for the CodeAlpha Python Programming internship.

## Features
- Finds email addresses using a regular expression
- Removes duplicates, ignoring capital letters
- Keeps the original order
- Saves the results to a new file
- Shows a clear message if the input file is missing or has no emails

## Project Files
- `email_extractor.py`: the main script
- `input.txt`: sample text containing emails
- `emails.txt`: output file, created when you run the script

## How to Run
1. Install Python 3.
2. Download this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python email_extractor.py
```

## Sample Input
```
Hello team, contact rahul@example.com or priya.sharma@college.ac.in.
HR: hr@company.co, duplicate: Rahul@example.com
Invalid ones: abc@, @xyz.com, hello.com
```

## Sample Output
```
Found 3 unique email(s):
 - rahul@example.com
 - priya.sharma@college.ac.in
 - hr@company.co
Saved to 'emails.txt'.
```

## Concepts Used
- `re` for pattern matching
- File handling
- Functions
- Dictionaries
- Exception handling

## Author
Kumari Reshu ([reshu25033](https://github.com/reshu25033))
