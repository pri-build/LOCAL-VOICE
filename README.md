# 📢 LOCAL VOICE – Community Issue Reporting Platform

LOCAL VOICE is a web-based community issue reporting platform developed using Python and Streamlit. It helps residents report local problems and allows administrators to manage, monitor, and resolve complaints efficiently.

## 🌟 Project Overview

In many communities, residents face problems such as damaged roads, garbage accumulation, water supply issues, non-functional street lights, and blocked drainage systems.

LOCAL VOICE provides a digital platform where users can submit complaints, track their status, and stay informed about the progress of reported issues.

## ✨ Features

- 📝 **Report an Issue:** Submit complaints with details, location, and images.
- 📋 **View Complaints:** Browse reported community issues.
- 🔎 **Track Complaint:** Check complaint status using a complaint ID.
- 📊 **Analytics Dashboard:** View complaint statistics and charts.
- 🔐 **Admin Dashboard:** Manage complaints and update their status.
- 💬 **Admin Remarks:** Add remarks to individual complaints.
- 🎨 **Modern UI:** Responsive-style interface with custom CSS styling.
- 🗄️ **Database Management:** Store complaint information using SQLite.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Streamlit | Web Application Framework |
| SQLite | Database |
| Pandas | Data Handling |
| Matplotlib | Data Visualization |
| HTML & CSS | UI Styling |
| Git & GitHub | Version Control |

## 📂 Project Structure

```text
LOCAL-VOICE/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
│
├── assets/
│   └── style.css
│
└── uploads/
    └── .gitkeep
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/pri-build/LOCAL-VOICE.git
```

### 2. Navigate to Project Folder

```bash
cd LOCAL-VOICE
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🗄️ Database

LOCAL VOICE uses SQLite to store complaint records, including:

- Complaint ID
- Resident Name
- Issue Category
- Complaint Title
- Description
- Location
- Image Path
- Complaint Status
- Reported Date
- Admin Remarks

## 🔮 Future Scope

- Email notifications for complaint updates.
- Google Maps integration for location tracking.
- User registration and authentication.
- Advanced complaint analytics.
- Online deployment for public access.

## 👩‍💻 Developer

**Priyanka Kumari**

GitHub: [@pri-build](https://github.com/pri-build)

## 📜 License

This project is developed for educational and academic purposes.

---

⭐ If you find this project useful, consider giving it a star on GitHub!