import getpass
import os

import psycopg2
from psycopg2 import sql

DB_NAME = "employee_assignment"
DB_USER = "postgres"
DB_HOST = "localhost"
DB_PORT = 5432


def connect_to_database(database_name, password):
    return psycopg2.connect(
        dbname=database_name,
        user=DB_USER,
        password=password,
        host=DB_HOST,
        port=DB_PORT,
    )


def create_database(password):
    connection = connect_to_database("postgres", password)
    connection.autocommit = True
    cursor = connection.cursor()

    cursor.execute(
        "SELECT 1 FROM pg_database WHERE datname = %s",
        (DB_NAME,),
    )
    if cursor.fetchone() is None:
        cursor.execute(
            sql.SQL("CREATE DATABASE {}").format(sql.Identifier(DB_NAME))
        )
        print("Database created successfully")
    else:
        print("Database already exists")

    cursor.close()
    connection.close()


def create_table(connection):
    cursor = connection.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS employees (
            id SERIAL PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER NOT NULL
        )
        """
    )
    connection.commit()
    cursor.close()
    print("Table is ready")


def insert_employee(connection):
    name = input("Enter employee name: ").strip()
    age = int(input("Enter employee age: "))

    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO employees (name, age) VALUES (%s, %s) RETURNING id",
        (name, age),
    )
    employee_id = cursor.fetchone()[0]
    connection.commit()
    cursor.close()
    print("Employee inserted successfully")
    return employee_id


def display_employees(connection):
    cursor = connection.cursor()
    cursor.execute("SELECT id, name, age FROM employees")
    rows = cursor.fetchall()

    print("\nEmployees:")
    for row in rows:
        print(row)

    cursor.close()


def find_employee_by_id(connection, employee_id):
    cursor = connection.cursor()
    cursor.execute(
        "SELECT id, name, age FROM employees WHERE id = %s",
        (employee_id,),
    )
    row = cursor.fetchone()

    print("\nEmployee matching the WHERE condition:")
    print(row if row is not None else "No employee found")
    cursor.close()


def truncate_employees(connection):
    cursor = connection.cursor()
    cursor.execute("TRUNCATE TABLE employees RESTART IDENTITY")
    connection.commit()
    cursor.close()
    print("Employee table cleared")


def main():
    password = os.environ.get("DB_PASSWORD") or getpass.getpass(
        "PostgreSQL password: "
    )
    create_database(password)
    connection = connect_to_database(DB_NAME, password)

    create_table(connection)
    employee_id = insert_employee(connection)
    display_employees(connection)
    find_employee_by_id(connection, employee_id)

    confirmation = input(
        "\nType TRUNCATE to delete all employee rows, or press Enter to keep them: "
    )
    if confirmation == "TRUNCATE":
        truncate_employees(connection)

    connection.close()


main()
