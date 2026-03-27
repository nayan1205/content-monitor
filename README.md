# Content Monitoring & Flagging System

## 📌 Overview

This project is a backend system built using Django and Django REST Framework that monitors external content based on user-defined keywords.

It scans content, calculates match scores, generates flags for relevant matches, and supports a human review workflow with suppression logic to prevent repeated irrelevant results.

---

## ⚙️ Tech Stack

* Python 3.x
* Django
* Django REST Framework
* SQLite (default database)

---

## 🚀 Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/nayan1205/content-monitor.git
cd content-monitor
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Run Server

```bash
python manage.py runserver
```

Server will run at:

```
http://127.0.0.1:8000/
```

---

## 📡 API Endpoints

### ➤ Create Keyword

**POST** `/api/keywords/`

```json
{
  "name": "django"
}
```

---

### ➤ Trigger Scan

**POST** `/api/scan/`

Triggers content ingestion and keyword matching.

---

### ➤ List Flags

**GET** `/api/flags/`

Returns all generated flags.

---

### ➤ Update Flag Status

**PATCH** `/api/flags/{id}/`

```json
{
  "status": "irrelevant"
}
```

Allowed values:

* `pending`
* `relevant`
* `irrelevant`

---

## 🧠 Matching Logic

Each content item is evaluated against keywords using a simple scoring system:

* Exact keyword match in title → **100**
* Partial keyword match in title → **70**
* Keyword match in body only → **40**
* No match → **0 (ignored)**

---

## 🚫 Suppression Logic (Core Feature)

To prevent repetitive noise:

* If a flag is marked **irrelevant**, it is **suppressed in future scans**
* It will only reappear if the content item is updated

### Implementation Details:

* Each flag stores `last_reviewed_at`
* During scan:

  * If status = `irrelevant` → skip flag
  * Unless `content.last_updated > last_reviewed_at`

This ensures that only **new or updated content** is reconsidered.

---

## 🏗️ Project Structure

```
content_monitor/
│
├── monitoring/
│   ├── models.py          # Database models
│   ├── serializers.py     # DRF serializers
│   ├── views.py           # API views
│   ├── urls.py            # API routes
│   │
│   ├── services/          # Business logic layer
│   │   ├── matcher.py     # Scoring logic
│   │   └── scanner.py     # Scan & suppression logic
│
├── content_monitor/
│   └── settings.py
│
├── manage.py
└── README.md
```

---

## 📂 Data Source

This implementation uses a **mock dataset** for content ingestion instead of integrating an external API.

Example:

```json
{
  "title": "Learn Django Fast",
  "body": "Django is a powerful Python framework",
  "source": "Blog A",
  "last_updated": "2026-03-20T10:00:00Z"
}
```

---

## ⚖️ Assumptions

* Keywords are case-insensitive string matches
* Content is uniquely identified by title
* Scan is triggered manually via API
* No authentication is implemented (out of scope)
* Duplicate handling is minimal for simplicity

---

## 🧪 Testing the API

### Using cURL:

```bash
# Create keyword
curl -X POST http://127.0.0.1:8000/api/keywords/ \
-H "Content-Type: application/json" \
-d '{"name": "django"}'

# Trigger scan
curl -X POST http://127.0.0.1:8000/api/scan/

# Get flags
curl http://127.0.0.1:8000/api/flags/

# Update flag
curl -X PATCH http://127.0.0.1:8000/api/flags/1/ \
-H "Content-Type: application/json" \
-d '{"status": "irrelevant"}'
```

---

## 🔧 Future Improvements

* Background processing using Celery
* Integration with real external APIs
* Advanced keyword matching (NLP)
* Authentication & user management
* Pagination and filtering
* Deduplication improvements

---

## 🎯 Design Decisions

* Business logic is separated into a **service layer (`services/`)**
* Views are kept lightweight and focused on request/response handling
* Simple and deterministic matching logic for clarity and testability
* Suppression logic implemented explicitly for correctness

---

## 👨‍💻 Author

Nayan Gupta
