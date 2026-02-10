# Cold Email Script (PDF-Based HR Outreach)

A Python automation script that sends personalized cold emails by reading HR / recruiter contact details from a **PDF file with a mandatory column-based format** and attaching a resume.

---

## 🚀 What This Script Does

- Reads HR contact details from a **PDF**
- The PDF **must contain specific columns**
- Extracts name, email, title, and company from the PDF
- Sends personalized emails via Gmail SMTP
- Attaches a resume PDF to every email
- Includes a **TEST MODE** for safe testing

---

## 📁 Project Structure

```plaintext
Cold_Email_Script/
├── HR_Contact_List.pdf                   # PDF with HR contacts (REQUIRED FORMAT)
├── Meghsham_Jambhulkar_Data_Engineer.pdf # Resume attachment
├── send_cold_emails.py                   # Main Python script
├── README.md                             # Documentation
