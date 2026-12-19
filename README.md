# 🎓 CampusVoice

### A Community-Driven Campus Issue Reporting & Smart Analytics Platform

> **When voices are scattered, we help them get found.**

🔗 **Live Demo:** https://campusvoice-chi.vercel.app/

📌 **Status:** Active Development | Hackathon Project

---

## 🌟 What is CampusVoice?

**CampusVoice** is a centralized campus issue reporting platform that empowers students to report, track, and amplify campus issues in a transparent and structured way.

It creates a direct bridge between students and campus administration, helping ensure that real problems receive attention.

We extended CampusVoice with **Snowflake and Streamlit** to transform campus feedback into meaningful analytical insights and support data-driven maintenance decisions.

---

## 🚀 Key Features

### 📣 1. Issue Reporting
- Report issues related to:
  - Academics
  - Hostel & Facilities
  - Infrastructure
  - Transport
  - Events & Activities
- Simple and structured reporting flow.

### 👍 2. Community Engagement
- Upvote issues that matter.
- Identify trending campus problems.
- Improve visibility through community participation.

### 🔍 3. Transparent Tracking
- Track issue progress through statuses such as:
  - Reported
  - In Progress
  - Resolved
- Improve visibility and accountability.

### 🛡️ 4. Safe & Secure
- Student identity protection.
- Responsible and moderated environment.
- Designed to encourage honest participation.

### 📊 5. Snowflake-Powered Analytics
We integrated Snowflake as an analytical data layer to analyze campus issue reports.

Key analytical capabilities:
- Category-wise issue analysis.
- Location-wise issue analysis.
- Report status analysis.
- Community upvote analysis.
- Identification of campus issue hotspots.
- Maintenance priority ranking.

### 📈 6. Interactive Streamlit Dashboard
A dedicated administrator-oriented dashboard built using Python and Streamlit.

The dashboard provides:
- Total report statistics.
- Issue status distribution.
- Category-wise visualizations.
- Location-based visualizations.
- Maintenance priority rankings.
- Detailed report data.

---

## 🧠 Smart Maintenance Priority Scoring

CampusVoice includes a prototype priority scoring approach to help identify locations that may require administrative attention.

**Priority Score = (5 × Open Reports) + Total Upvotes**

Where:
- Open Reports represent unresolved issues.
- Total Upvotes represent community attention.

A higher score indicates a location that may deserve closer attention.

*Note: This is a prototype heuristic for prioritization, not a machine-learning prediction model.*

---

## 🏗️ System Architecture

```text
Students
   |
   v
CampusVoice Website
   |
   v
Firebase Backend
   |
   v
Campus Reports Dataset
   |
   v
Snowflake Data Warehouse
   |
   v
SQL Analytics & Aggregations
   |
   v
Streamlit Dashboard
   |
   v
Campus Insights & Maintenance Priorities
```

*Snowflake is currently used as the analytical data layer. Automatic live synchronization with Firebase is not claimed.*

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React + TypeScript |
| Styling | Tailwind CSS |
| UI Components | ShadCN UI |
| Routing | React Router |
| State Management | React Hooks |
| Backend | Firebase (Auth + Firestore) |
| Media | Cloudinary |
| Data Warehouse | Snowflake |
| Query Language | SQL |
| Analytics Dashboard | Python + Streamlit |
| Data Processing | Pandas |
| Deployment | Vercel (Website) |

---

## 📁 Project Structure

```text
CampusVoice-Snowflake/
│
├── public/
├── src/
├── streamlit_app.py
├── CampusVoice_Setup.sql
├── README.md
├── .gitignore
└── package.json
```

---

## ⚙️ Running the Project

### 1. Run the CampusVoice Website

Clone the repository:

```bash
git clone https://github.com/hiral17234/CampusVoice-Snowflake.git
```

Navigate into the project:

```bash
cd CampusVoice-Snowflake
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

### 2. Set Up Snowflake

1. Log in to your Snowflake account.
2. Open a SQL Worksheet.
3. Execute the queries in `CampusVoice_Setup.sql`.
4. Verify the database, schema, warehouse, and reports table.
5. Run the analytical queries to explore campus issue data.

### 3. Run the Streamlit Dashboard

Install the required Python packages:

```bash
pip install streamlit pandas
```

Configure your Snowflake connection securely using Streamlit secrets.

Run the dashboard:

```bash
streamlit run streamlit_app.py
```

---

## 💡 Why CampusVoice?

Traditional campus communication systems can be fragmented, slow, and difficult to track.

CampusVoice combines:
- A centralized issue reporting platform.
- Community-driven visibility.
- Transparent issue tracking.
- Snowflake-powered data analysis.
- Interactive visualizations.
- Data-supported maintenance prioritization.

**Our goal is to move beyond collecting complaints and turn campus feedback into actionable insights.**

---

## 🔮 Future Scope

- Automated Firebase-to-Snowflake data synchronization.
- Real-time analytics updates.
- Predictive maintenance analytics.
- Advanced issue trend detection.
- Notifications for administrators.
- Expanded campus performance insights.

---

## 📄 License

This project is developed for academic and educational purposes.

---

## ✨ Built With Purpose

**CampusVoice — Giving students a platform where their voices matter.**

---

## 👩‍💻 Developer

**Hiral Goyal**

B.Tech Mathematics & Computing

Madhav Institute of Technology & Science (MITS), Gwalior
