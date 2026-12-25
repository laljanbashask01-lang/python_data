import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_DIR = BASE_DIR / "database"
DB_PATH = DB_DIR / "company.db"


def create_database():
    DB_DIR.mkdir(exist_ok=True)

    departments_df = pd.read_csv(DATA_DIR / "departments.csv")
    employees_df = pd.read_csv(DATA_DIR / "employees.csv")
    projects_df = pd.read_csv(DATA_DIR / "projects.csv")
    assignments_df = pd.read_csv(DATA_DIR / "project_assignments.csv")

    conn = sqlite3.connect(DB_PATH)

    departments_df.to_sql("departments", conn, if_exists="replace", index=False)
    employees_df.to_sql("employees", conn, if_exists="replace", index=False)
    projects_df.to_sql("projects", conn, if_exists="replace", index=False)
    assignments_df.to_sql("project_assignments", conn, if_exists="replace", index=False)

    conn.commit()
    conn.close()

    print(f"SQLite database created successfully: {DB_PATH}")
    print("Tables created: departments, employees, projects, project_assignments")


if __name__ == "__main__":
    create_database()
