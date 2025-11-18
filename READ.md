# Python Email Automation Bot

## Overview
This project is a simple **Email Automation Bot** built using Python and Gmail SMTP.  
It can send:
- A single test email
- Bulk emails using a `contacts.csv` file
- Template-based emails (welcome / reminder) to all contacts

## Features
- Uses Gmail SMTP with App Password for secure authentication
- Reads contact list from `contacts.csv`
- Supports plain bulk emails and template-based emails
- Logs all activity to `logs.txt` with timestamps
- Simple command-line menu for easy use

## Folder Structure
```text
email_bot/
    main.py
    contacts.csv
    logs.txt          # created automatically
    templates/
        welcome.txt
        reminder.txt