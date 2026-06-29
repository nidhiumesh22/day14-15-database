-- Create Employees Table
CREATE TABLE IF NOT EXISTS employees (
    employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    email TEXT NOT NULL
);

-- Create Departments Table
CREATE TABLE IF NOT EXISTS departments (
    department_id INTEGER PRIMARY KEY AUTOINCREMENT,
    department_name TEXT NOT NULL
);

-- Insert Departments
INSERT INTO departments (department_name) VALUES
('HR'),
('IT'),
('Finance');

-- Insert Employees
INSERT INTO employees (name, department, email) VALUES
('John','IT','john@gmail.com'),
('Alice','HR','alice@gmail.com'),
('Bob','Finance','bob@gmail.com');

-- Select All Employees
SELECT * FROM employees;

-- Select Employee by ID
SELECT * FROM employees
WHERE employee_id = 1;

-- Update Employee Department
UPDATE employees
SET department='HR'
WHERE employee_id=1;

-- Delete Employee
DELETE FROM employees
WHERE employee_id=3;