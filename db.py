import sqlite3

DB_NAME = "company.db"

def connect():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS employees(
        employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        department TEXT,
        email TEXT
    )
    """)

    conn.commit()
    conn.close()


def get_all():
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM employees")
    rows = cur.fetchall()

    conn.close()

    return [dict(row) for row in rows]


def get_one(emp_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM employees WHERE employee_id=?",
        (emp_id,)
    )

    row = cur.fetchone()

    conn.close()

    if row:
        return dict(row)

    return None


def add_employee(name, department, email):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO employees(name,department,email) VALUES(?,?,?)",
        (name, department, email)
    )

    conn.commit()

    emp_id = cur.lastrowid

    conn.close()

    return get_one(emp_id)


def update_employee(emp_id, name, department, email):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    UPDATE employees
    SET name=?, department=?, email=?
    WHERE employee_id=?
    """, (name, department, email, emp_id))

    conn.commit()
    conn.close()

    return get_one(emp_id)


def delete_employee(emp_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM employees WHERE employee_id=?",
        (emp_id,)
    )

    conn.commit()
    conn.close()