# Tooling Management Application

## Overview

This project is a Tooling Management Application built using FastAPI, SQLAlchemy, Alembic and MySQL. The application manages tooling information along with production and performance .

The backend follows a modular architecture with:

* CRUD Operations
* Request Validation
* SQLAlchemy Relationships
* Alembic Database Migrations
* MySQL Integration

---

# Tech Stack

* Python 3.14
* FastAPI
* SQLAlchemy
* Alembic
* MySQL

---

# Features

## Tool Management

* Create Tool
* Fetch Tool
* Fetch All Tools
* Update Tool

## Production Management

* Create Production Records
* Fetch Production Records
* Update Production Records
* Delete Production Records

## Performance Management

* Create Performance Records
* Fetch Performance Records
* Update Performance Records
* Delete Performance Records


---

# Database Relationships

* One Make can have many Models
* One Model can have many Tools
* One Tool can have many Production Records
* One Tool can have many Performance Records

---

# Project Structure

```text
toolingManagementApp/
│
├── alembic/
├── app/
│   ├── config/
│   ├── controllers/
│   ├── middleware/
│   ├── models/
│   ├── validator/
│   ├── utils/
│   ├── seed/
│   └── main.py
│
├── docs/
│   ├── Tooling_Records_Schema_ER_Diagram.png
│   └── ER Schema Datatypes - Tooling Records.xlsx
│
├── requirements.txt
├── alembic.ini
├── .env
├── .gitignore
└── README.md
```

---

# API Endpoints

## Tool Routes

| Method | Endpoint         |
| ------ | ---------------- |
| POST   | /tools           |
| GET    | /tools           |
| GET    | /tools/{tool_id} |
| PATCH  | /tools/{tool_id} |
| DELETE | /tools/{tool_id} -- API WAS IMPLEMENTED BUT COULDN'T FIND THE FEATURE IN DESIGN HENCE DIDNT FINISH THIS API. |

---

## Production Routes

| Method | Endpoint                                    |
| ------ | ------------------------------------------- |
| POST   | /tools/{tool_id}/production                 |
| GET    | /tools/{tool_id}/production                 |
| PATCH  | /tools/{tool_id}/production/{production_id} |
| DELETE | /tools/{tool_id}/production/{production_id} |

---

## Performance Routes

| Method | Endpoint                                      |
| ------ | --------------------------------------------- |
| POST   | /tools/{tool_id}/performance                  |
| GET    | /tools/{tool_id}/performance                  |
| PATCH  | /tools/{tool_id}/performance/{performance_id} |
| DELETE | /tools/{tool_id}/performance/{performance_id} |

---

## Make Routes

| Method | Endpoint                                      |
| ------ | --------------------------------------------- |
| GET    | /make                                         |

---

## Model Routes

| Method | Endpoint                                      |
| ------ | --------------------------------------------- |
| GET    | /model                                        |

---

# ER Diagram

![ER Diagram](docs/Tooling_Records_Schema_ER_Diagram.png)
---

## Excel Sheet

You can find the excel sheet in this path `docs/ER Schema Datatypes - Tooling Records.xlsx` . This file contains all ER schema data types.

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone https://github.com/kiranbl/ToolingMastersRecordManagementApp.git
```

---

## 2. Navigate To Project

```bash
cd toolingManagementApp
```

---

## 3. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# MySQL Database Setup

## Create Database

```sql
CREATE DATABASE tooling_db;
```

---

## Configure Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=mysql+pymysql://<YOUR USER NAME>:<YOUR DB PASSWORD>@localhost:3306/tooling_db
```

---

# Alembic Migration Setup

## Generate Migration

```bash
alembic revision --autogenerate -m "initial migration"
```

---

## Apply Migration

```bash
alembic upgrade head
```

---

# Run Application

```bash
uvicorn app.main:app --reload
```
Once the application starts the dummy data for Make and Model tables runs if there is not data. I haven't designed create, update and delete API's for these as I felt they were a bit unnecessary for this particular project. But will surely include it in the future. I have designed the routes to get the data from make and model tables. It's mentioned in the above documentation.
Application runs at:

```text
http://127.0.0.1:8000
```

---

# API Documentation

## Swagger UI

```text
http://127.0.0.1:8000/docs
```

## ReDoc

```text
http://127.0.0.1:8000/redoc
```

---

# Validation Example

## Empty Update Body

```json
{}
```

Response:

```json
{
  "detail": "Request body cannot be empty"
}
```

---

# Future Improvements

* Authentication & Authorization
* Pagination
* Search & Filtering
* Unit Testing

---

# Author

Kiran Bhaskaran Lakshman
