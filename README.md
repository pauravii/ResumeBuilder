<p align="center">
  <img src="screenshots/resumego-banner.png" alt="ResumeGo Online Resume Builder" width="100%">
</p>
# ResumeGo – Online Resume Builder

<p align="center">
A web-based application designed to help users create professional resumes through a simple form-based process and multiple resume templates.
</p>

## 📌 About the Project

ResumeGo is a web-based Resume Builder application developed using Python Flask, HTML, CSS, JavaScript, and MySQL.

The application allows users to register and log in, enter their personal, educational, and professional details, choose from four different resume templates, preview their resumes, and download them in PDF format.

ResumeGo aims to make resume creation simpler, more organized, and accessible through an easy-to-use interface.

## 🎯 Project Objectives

- Simplify the resume creation process.
- Provide multiple resume template options.
- Collect and organize personal and educational information.
- Offer a user-friendly interface.
- Enable PDF generation and downloading.
- Implement user registration and login functionality.

## ✨ Key Features

### 1. User Authentication
- User registration.
- Login using email and password.
- Duplicate email checking during registration.
- Session-based access to application pages.
- Logout functionality.

### 2. Resume Information Form
- Personal information.
- Educational qualifications (10th, 12th, and graduation).
- Technical and other skills.
- Work experience.
- Professional summary or career objective.
- Hobbies and languages.

### 3. Form Completion Progress
- Dynamic progress bar.
- Updates according to the information entered by the user.

### 4. Multiple Resume Templates
- Four different resume designs.
- Template selection interface.
- Option to return and edit entered information.

### 5. PDF Generation
- Resume preview.
## 📸 Project Screenshots

### 1. Login Page
![ResumeGo Login](screenshots/login.png)

### 2. Signup Page
![ResumeGo Signup](screenshots/signup.png)

### 3. Dashboard
![ResumeGo Dashboard](screenshots/dashboard1.png)

### 4. Dashboard – Additional View
![ResumeGo Dashboard Details](screenshots/dashboard2.png)

### 5. Resume Template Selection
![ResumeGo Template Selection](screenshots/templateselection.png)

### 6. Generated Resume Preview
![ResumeGo Resume Preview](screenshots/preview.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Web page structure |
| CSS3 | Styling and layouts |
| JavaScript | Client-side functionality |
| MySQL | Database management |
| MySQL Connector | Database connectivity |
| HTML2PDF.js | PDF generation |
| Local Storage | Temporary browser-side resume data storage |

## 🗄️ Database

ResumeGo uses MySQL with a database named `resumego_db`.

The database schema includes:

**Users Table**
- User ID
- Full Name
- Email
- Contact
- Password
- Account Creation Date

**Resumes Table**
- Resume ID
- User ID
- Personal Information
- Education
- Skills
- Experience
- Projects
- Achievements
- Creation and Update Dates

Note: The resume form currently uses browser local storage for resume information. The resumes table is defined in the SQL schema but is not yet integrated into the application workflow.

## 📂 Project Structure

```text
ResumeBuilder/
│
├── app.py
├── sqlfile.sql
│
├── login.html
├── signup.html
├── info.html
├── templates.html
│
├── template1.html
├── template2.html
├── template3.html
├── template4.html
│
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.x
- MySQL Server
- Flask
- MySQL Connector for Python
- A web browser

### Step 1: Clone the Repository

```bash
git clone https://github.com/pauravii/ResumeBuilder.git
```

### Step 2: Navigate to the Project

```bash
cd ResumeBuilder
```

### Step 3: Install Dependencies

```bash
pip install Flask mysql-connector-python
```

### Step 4: Configure MySQL

1. Open MySQL Workbench.
2. Execute the `sqlfile.sql` script.
3. Configure your database connection using environment variables or secure configuration.
4. Ensure the application can connect to `resumego_db`.

### Step 5: Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/login
```

Note: Before running, configure the database connection and ensure Flask's HTML templates and static assets are placed in their expected directories.

## 🔮 Future Enhancements

- ATS compatibility analysis and resume scoring.
- Save and manage multiple resumes.
- Secure password hashing.
- Improved resume customization.
- Additional professional resume templates.
- Enhanced database integration.
- Responsive user interface improvements.

## 👩‍💻 Developer

**Pauravi Milind Desai**

GitHub: https://github.com/pauravii

## 📄 Project Information

This project was developed for educational purposes as a web application development project.
