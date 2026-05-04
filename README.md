# 🎓 Edu-Resource Repository
### *A Smart, Centralized Academic Material Management System*

[![Django Version](https://img.shields.io/badge/Django-4.2+-092e20?style=for-the-badge&logo=django)](https://www.djangoproject.com/)
[![Bootstrap Version](https://img.shields.io/badge/Bootstrap-5.3-7952b3?style=for-the-badge&logo=bootstrap)](https://getbootstrap.com/)
[![Status](https://img.shields.io/badge/Status-Complete-success?style=for-the-badge)](https://github.com/)

---

## 🌟 Overview
**Edu-Resource Repository** is a high-performance academic management platform designed for modern universities. It allows students and faculty to seamlessly upload, categorize, and retrieve educational materials. 

Built on the **MVT (Model-View-Template)** architecture, the system prioritizes speed, clean UI/UX, and robust search capabilities to solve the problem of fragmented academic resources.

---

## 🚀 Key Features

### 🔍 Smart Search Engine
Utilizes **Django Field Lookups** (`__icontains`) and **Complex Queries** (`Q` objects) to provide an intuitive search experience. Users can search by title or description keywords simultaneously.

### 🏗️ Advanced Template Inheritance
The interface is built using a **Master/Content block strategy**. This ensures:
*   **Consistency:** Global Navigation and Footers across all pages.
*   **Scalability:** Easy to add new modules without rewriting UI code.
*   **Responsive Design:** Fully optimized for Mobile, Tablet, and Desktop using **Bootstrap 5**.

### 📂 Dynamic Categorization
Materials are organized through a relational database structure, allowing for:
*   Category-specific filtering.
*   Visual identification via **FontAwesome** integration.
*   Automated metadata tracking (Upload dates, file types).

---

## 🛠️ Tech Stack
*   **Backend:** Python 3.x, Django 4.2+
*   **Frontend:** HTML5, CSS3, JavaScript (ES6)
*   **Styling:** Bootstrap 5, FontAwesome 6
*   **Database:** SQLite3 (Development-ready)

---

## 📸 Interface Preview
*   **Hero Section:** Minimalist search interface with high-impact typography.
*   **Resource Grid:** Interactive cards displaying material details and download links.
*   **Admin Dashboard:** Secure backend for staff to manage educational content.

---

## ⚙️ Installation & Setup

1. **Clone the project & Navigate:**
   ```bash
   cd edu_repo
