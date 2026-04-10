-- Employee Database Schema
-- Author: Anand Kumar

CREATE TABLE IF NOT EXISTS employees (
    id            INTEGER  PRIMARY KEY AUTOINCREMENT,
    name          TEXT     NOT NULL,
    department    TEXT     NOT NULL,
    designation   TEXT     NOT NULL,
    salary        REAL     NOT NULL,
    email         TEXT     UNIQUE NOT NULL,
    phone         TEXT,
    joining_date  TEXT
);

-- Sample Data
INSERT INTO employees (name, department, designation, salary, email, phone, joining_date) VALUES
('Anand Kumar',   'Engineering', 'Software Test Engineer', 45000, 'anand@company.com',  '9880405171', '2022-11-01'),
('Priya Sharma',  'HR',          'HR Manager',             60000, 'priya@company.com',   '9876543210', '2021-06-15'),
('Rahul Verma',   'Finance',     'Accountant',             50000, 'rahul@company.com',   '9812345678', '2020-03-10'),
('Sneha Patel',   'Engineering', 'Python Developer',       55000, 'sneha@company.com',   '9845678901', '2023-01-20'),
('Amit Singh',    'Marketing',   'Marketing Executive',    40000, 'amit@company.com',    '9867890123', '2022-07-05');
