# Cold Email Script (PDF-Based HR Outreach Automation)

A Python automation script that reads HR / recruiter contact details from a **PDF file in a fixed tabular format** and sends personalized cold emails with a resume attached.

---

## 🚀 Overview

This project automates professional cold outreach by:

- Reading HR contact details from a **structured table inside a PDF**
- Validating email addresses before sending
- Sending personalized emails via Gmail SMTP
- Attaching a resume PDF to each email
- Providing a **TEST MODE** to avoid accidental mass emails

This script is ideal for job applications, recruiter outreach, and professional networking.

---

## 🗂 Project Structure

```plaintext
Cold_Email_Script/
├── HR_Contact_List.pdf                     # PDF containing HR contacts (table format)
├── Meghsham_Jambhulkar_Data_Engineer.pdf   # Resume attached in emails
├── send_cold_emails.py                     # Main Python script
├── README.md                               # Documentation
