"""
operations.py - All CRUD operations for the Employee Database
"""

from utils.db import get_connection


# ─────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────
def add_employee():
    print("\n--- Add New Employee ---")
    name        = input("  Full Name       : ").strip()
    department  = input("  Department      : ").strip()
    designation = input("  Designation     : ").strip()
    email       = input("  Email           : ").strip()
    phone       = input("  Phone           : ").strip()
    joining_date= input("  Joining Date (YYYY-MM-DD): ").strip()

    while True:
        try:
            salary = float(input("  Salary (INR)    : ").strip())
            break
        except ValueError:
            print("  [!] Please enter a valid number for salary.")

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO employees (name, department, designation, salary, email, phone, joining_date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, department, designation, salary, email, phone, joining_date))
        conn.commit()
        print(f"\n  [✓] Employee '{name}' added successfully! (ID: {cursor.lastrowid})")
    except Exception as e:
        print(f"\n  [!] Error: {e}")
    finally:
        conn.close()


# ─────────────────────────────────────────
# READ — View All
# ─────────────────────────────────────────
def view_all_employees():
    print("\n--- All Employees ---")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees ORDER BY id")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("  [!] No employee records found.")
        return

    print(f"\n  {'ID':<5} {'Name':<20} {'Department':<15} {'Designation':<20} {'Salary':>10}  {'Email':<25}")
    print("  " + "-" * 100)
    for row in rows:
        print(f"  {row[0]:<5} {row[1]:<20} {row[2]:<15} {row[3]:<20} {row[4]:>10.2f}  {row[5]:<25}")
    print(f"\n  Total records: {len(rows)}")


# ─────────────────────────────────────────
# READ — Search
# ─────────────────────────────────────────
def search_employee():
    print("\n--- Search Employee ---")
    keyword = input("  Enter Employee ID or Name: ").strip()

    conn = get_connection()
    cursor = conn.cursor()

    # Try ID first, then name
    if keyword.isdigit():
        cursor.execute("SELECT * FROM employees WHERE id = ?", (int(keyword),))
    else:
        cursor.execute("SELECT * FROM employees WHERE name LIKE ?", (f"%{keyword}%",))

    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print(f"  [!] No employee found matching '{keyword}'.")
        return

    print(f"\n  {'ID':<5} {'Name':<20} {'Dept':<15} {'Designation':<20} {'Salary':>10}  {'Email':<25}  {'Phone':<15}  {'Joined'}")
    print("  " + "-" * 120)
    for row in rows:
        print(f"  {row[0]:<5} {row[1]:<20} {row[2]:<15} {row[3]:<20} {row[4]:>10.2f}  {row[5]:<25}  {row[6]:<15}  {row[7]}")


# ─────────────────────────────────────────
# UPDATE
# ─────────────────────────────────────────
def update_employee():
    print("\n--- Update Employee ---")
    emp_id = input("  Enter Employee ID to update: ").strip()

    if not emp_id.isdigit():
        print("  [!] Invalid ID.")
        return

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees WHERE id = ?", (int(emp_id),))
    row = cursor.fetchone()

    if not row:
        print(f"  [!] No employee found with ID {emp_id}.")
        conn.close()
        return

    print(f"\n  Current record: {row[1]} | {row[2]} | {row[3]} | Salary: {row[4]}")
    print("  (Press Enter to keep current value)\n")

    name        = input(f"  Name [{row[1]}]        : ").strip() or row[1]
    department  = input(f"  Department [{row[2]}]  : ").strip() or row[2]
    designation = input(f"  Designation [{row[3]}]: ").strip() or row[3]
    email       = input(f"  Email [{row[5]}]       : ").strip() or row[5]
    phone       = input(f"  Phone [{row[6]}]       : ").strip() or row[6]

    salary_input = input(f"  Salary [{row[4]}]      : ").strip()
    salary = float(salary_input) if salary_input else row[4]

    try:
        cursor.execute("""
            UPDATE employees
            SET name=?, department=?, designation=?, salary=?, email=?, phone=?
            WHERE id=?
        """, (name, department, designation, salary, email, phone, int(emp_id)))
        conn.commit()
        print(f"\n  [✓] Employee ID {emp_id} updated successfully!")
    except Exception as e:
        print(f"\n  [!] Error: {e}")
    finally:
        conn.close()


# ─────────────────────────────────────────
# DELETE
# ─────────────────────────────────────────
def delete_employee():
    print("\n--- Delete Employee ---")
    emp_id = input("  Enter Employee ID to delete: ").strip()

    if not emp_id.isdigit():
        print("  [!] Invalid ID.")
        return

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM employees WHERE id = ?", (int(emp_id),))
    row = cursor.fetchone()

    if not row:
        print(f"  [!] No employee found with ID {emp_id}.")
        conn.close()
        return

    confirm = input(f"  Are you sure you want to delete '{row[0]}'? (yes/no): ").strip().lower()
    if confirm == "yes":
        cursor.execute("DELETE FROM employees WHERE id = ?", (int(emp_id),))
        conn.commit()
        print(f"\n  [✓] Employee '{row[0]}' deleted successfully!")
    else:
        print("  [!] Delete cancelled.")

    conn.close()
