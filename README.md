<p align="center">
  <img src="assets/banner.png" alt="Intelligent AI Lead Intelligence & Qualification Platform" width="100%">
</p>

#  Intelligent AI Lead Intelligence & Qualification Platform

<p align="center">

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20API-black?logo=flask)
![n8n](https://img.shields.io/badge/n8n-Workflow%20Automation-orange?logo=n8n)
![Ollama](https://img.shields.io/badge/Ollama-Llama%203.2-6f42c1)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)
![Chart.js](https://img.shields.io/badge/Chart.js-Analytics-FF6384?logo=chartdotjs)
![HTML5](https://img.shields.io/badge/Frontend-HTML5-E34F26?logo=html5)
![CSS3](https://img.shields.io/badge/Style-CSS3-1572B6?logo=css3)
![JavaScript](https://img.shields.io/badge/JavaScript-Interactive-F7DF1E?logo=javascript)
![Git](https://img.shields.io/badge/Version%20Control-Git-F05032?logo=git)
![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?logo=github)

</p>

---

#  Project Overview

The **Intelligent AI Lead Intelligence & Qualification Platform** is a complete end-to-end AI Automation solution developed during **Week 02 of the AI Automation Engineering learning journey**.

The platform simulates how modern AI Automation consultancies receive, analyze, prioritize, and manage incoming business leads through an intelligent workflow.

Instead of relying on manual lead management, the platform automates the complete business pipeline—from customer submission to AI-powered analysis, database storage, reporting, and business intelligence.

The solution integrates multiple technologies into one production-style automation system including:

- Professional Lead Submission Portal
- Flask REST API
- n8n Workflow Automation
- AI Research using Ollama (Llama 3.2)
- SQLite Database
- Business Analytics Dashboard
- Automated Email Notifications
- Workflow Reporting
- Activity Tracking

The project was designed with a modular architecture so that additional business services can be integrated with minimal changes in the future.

---

#  Key Features

##  Professional Lead Submission Portal

- Production-style business lead submission interface
- Responsive modern UI
- Professional SaaS-inspired design
- Automatic workflow triggering

---

##  AI-Powered Lead Intelligence

- AI-generated lead summary
- Business opportunity analysis
- Lead quality assessment
- AI recommendations
- AI processing status tracking

---

##  Intelligent Workflow Automation

- Production n8n workflow
- Automated lead validation
- Lead categorization
- Priority assignment
- Business workflow orchestration

---

##  SQLite Business Database

- Lead storage
- AI output storage
- Workflow tracking
- Duplicate lead prevention
- Historical business records

---

##  Business Intelligence Dashboard

- Live business metrics
- Dashboard cards
- Interactive charts
- Latest leads table
- Reporting module

---

##  Automated Email Notifications

- Customer confirmation email
- Internal team notification
- Dynamic email generation
- Professional email templates

---

##  Business Reporting

- Lead Summary
- Category Analytics
- Priority Analytics
- Workflow Metrics
- Activity History

---

#  Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3.13 | Backend Development |
| Flask | REST API & Web Application |
| n8n | Workflow Automation Engine |
| Ollama (Llama 3.2) | AI Lead Analysis |
| SQLite | Business Database |
| HTML5 | Frontend Interface |
| CSS3 | Responsive Styling |
| JavaScript | Dashboard Interactivity |
| Chart.js | Business Analytics |
| JSON | Data Exchange |
| REST API | Communication Layer |
| Git | Version Control |
| GitHub | Repository Hosting |

---

#  System Architecture

<p align="center">
  <img src="assets/system_architecture.png" width="100%">
</p>

---


#  Project Workflow

## 1️⃣ Workflow Initialization

<p align="center">
<img src="screenshots/0_Workflow_Initialization.png" width="95%">
</p>

Initial production workflow before execution.

---

## 2️⃣ Lead Submission Portal

<p align="center">
<img src="screenshots/01_lead_submission_portal.png" width="95%">
</p>

Professional web-based business lead submission interface.

---

## 3️⃣ AI Processing Screen

<p align="center">
<img src="screenshots/02_ai_processing_screen.png" width="95%">
</p>

Animated processing page displayed while the workflow executes.

---

## 4️⃣ Submission Success

<p align="center">
<img src="screenshots/03_submission_success.png" width="95%">
</p>

Confirmation page displaying the Lead ID and submission details.

---

## 5️⃣ Complete n8n Workflow

<p align="center">
<img src="screenshots/04_Complete Workflow.png" width="95%">
</p>

Complete production automation workflow developed in n8n.

---

## 6️⃣ AI Research Agent

<p align="center">
<img src="screenshots/05_ai_research_agent.png" width="95%">
</p>

AI-powered business analysis using Ollama Llama 3.2.

---

## 7️⃣ SQLite Database

<p align="center">
<img src="screenshots/06_sqlite_database.png" width="95%">
</p>

Persistent storage of processed business leads.

---

## 8️⃣ Business Dashboard

<p align="center">
<img src="screenshots/07_dashboard_overview.png" width="95%">
</p>

Interactive dashboard displaying business KPIs.

---

## 9️⃣ Latest Leads

<p align="center">
<img src="screenshots/08_latest_leads.png" width="95%">
</p>

Latest processed leads displayed inside the dashboard.

---

## 🔟 Business Analytics

<p align="center">
<img src="screenshots/09_business_analytics.png" width="95%">
</p>

Charts visualizing lead distribution and business insights.

---

## 1️⃣1️⃣ Reporting Module

<p align="center">
<img src="screenshots/10_reporting_module.png" width="95%">
</p>

Business reports generated from stored lead data.

---

## 1️⃣2️⃣ Team Notification

<p align="center">
<img src="screenshots/11_team_notification.png" width="95%">
</p>

Automated internal email notification sent to the business team.

---

## 1️⃣3️⃣ Customer Confirmation

<p align="center">
<img src="screenshots/12_customer_confirmation.png" width="95%">
</p>

Professional confirmation email automatically sent to the customer.

---

##  Successful Workflow Execution

<p align="center">
<img src="screenshots/13_successful_execution.png" width="95%">
</p>

Final successful execution of the complete AI Automation Pipeline.

---

#  Installation Guide

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/intelligent-ai-lead-intelligence-platform.git
```

```bash
cd intelligent-ai-lead-intelligence-platform
```

---

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate the Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r api/requirements.txt
```

---

## 5. Start Ollama

```bash
ollama serve
```

Ensure the **Llama 3.2** model is installed:

```bash
ollama run llama3.2
```

---

## 6. Start the Flask Application

```bash
cd api
python app.py
```

The application will be available at:

```
http://localhost:5000
```

---

## 7. Start n8n

```bash
n8n start
```

Import the provided workflow and activate it.

---

## 8. Access the Application

**Lead Submission Portal**

```
http://localhost:5000
```

**Business Dashboard**

```
http://localhost:5000/dashboard
```

---

#  Workflow Explanation

The project follows a complete end-to-end business automation pipeline.

```text
Customer
   │
   ▼
Lead Submission Portal
   │
   ▼
Processing Screen
   │
   ▼
Flask REST API
   │
   ▼
Production n8n Webhook
   │
   ▼
Data Refinement
   │
   ▼
Validation
   │
   ▼
Lead Categorization
   │
   ▼
Priority Assignment
   │
   ▼
AI Research Agent
   │
   ▼
AI Lead Profile
   │
   ▼
Merge AI Results
   │
   ▼
Prepare AI Record
   │
   ▼
SQLite Database
   │
   ├──────────────► Team Notification
   │
   ├──────────────► Customer Confirmation
   │
   ▼
Business Reports
   │
   ▼
Business Intelligence Dashboard
```

Every processed lead follows the same standardized execution path, ensuring consistent AI analysis, secure storage, reporting, and notification.

---


#  Author

**Abdul Qadeer**

Cloud Practitioner | AI Automation Engineering Learner | Cloud Security Enthusiast

### Learning Track

AI Automation Engineering


---

Connect with me on LinkedIn to follow my AI Automation Engineering learning journey and future projects.

---

#  License

This project is licensed under the **MIT License**.

You are free to:

- Use
- Modify
- Learn from
- Share

the project while retaining proper attribution.

For complete license information, refer to the **LICENSE** file included in this repository.

---

#  Acknowledgements

This project was developed as part of my **AI Automation Engineering** learning journey with the objective of gaining practical experience in building production-style automation systems.

---

<div align="center">

### ⭐ If you found this project useful, consider giving it a Star!

**Built with ❤️ as part of my AI Automation Engineering Portfolio**

</div>