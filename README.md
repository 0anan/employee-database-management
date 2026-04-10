<<<<<<< HEAD
# Employee Database Management System

A command-line CRUD application to manage employee records, built using **Python** and **SQLite (SQL)**.

---

## Features

- Add new employee records
- View all employees in a formatted table
- Search employee by ID or Name
- Update existing employee details
- Delete employee records
- Persistent storage using SQLite database

---

## Tech Stack

| Technology | Usage |
|---|---|
| Python 3.7+ | Core application logic |
| SQLite (via `sqlite3`) | Database storage |
| SQL | Queries — SELECT, INSERT, UPDATE, DELETE |

---

## Project Structure

```
employee_db/
├── main.py               # Entry point — main menu
├── employees.db          # SQLite database (auto-created on first run)
├── requirements.txt      # Dependencies
├── sql/
│   └── schema.sql        # Table schema + sample data
└── utils/
    ├── __init__.py
    ├── db.py             # Database connection & initialization
    └── operations.py     # All CRUD operations
```

---

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/employee-database-management.git
cd employee-database-management
```

### 2. Run the application
```bash
python main.py
```

> No external libraries needed. Uses Python's built-in `sqlite3` module.

---

## Usage

```
=============================================
   EMPLOYEE DATABASE MANAGEMENT SYSTEM
=============================================
  1. Add New Employee
  2. View All Employees
  3. Search Employee by ID or Name
  4. Update Employee Details
  5. Delete Employee
  6. Exit
=============================================
```

---

## Database Schema

```sql
CREATE TABLE employees (
    id            INTEGER  PRIMARY KEY AUTOINCREMENT,
    name          TEXT     NOT NULL,
    department    TEXT     NOT NULL,
    designation   TEXT     NOT NULL,
    salary        REAL     NOT NULL,
    email         TEXT     UNIQUE NOT NULL,
    phone         TEXT,
    joining_date  TEXT
);
```

---

## Author

**Anand Kumar**
- Email: anandk1839@gmail.com
- Location: Bengaluru, India

---

## License

This project is open source and available under the [MIT License](LICENSE).
=======
# employee-database-management
>>>>>>> a874f6699f092e29583260279836f98857d44676
