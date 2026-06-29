# Employee API with SQLite

## Requirements

- Python
- FastAPI
- Uvicorn

## Install

```bash
pip install fastapi uvicorn
```

## Run

```bash
uvicorn main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

## Features

- Add Employee
- View All Employees
- View Employee by ID
- Update Employee
- Delete Employee

Data is stored permanently in SQLite (`company.db`).