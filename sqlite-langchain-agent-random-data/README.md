# SQLite + Streamlit + LangChain SQL Agent + Groq

This is a beginner-friendly practice project for learning how to connect a local SQLite database with a Streamlit web app and a LangChain SQL Agent using Groq as the LLM provider.

The data is fully fictional and uses random names, so it is safe for practice and experimentation.

---

## What This Project Does

You can ask questions in normal English, such as:

```text
What is the average salary by department?
```

The app sends your question to a LangChain SQL Agent. The agent checks the database schema, creates a SQL query, executes it on SQLite, and returns a readable answer.

---

## Folder Structure

```text
sqlite-langchain-agent-random-data/
│
├── app.py
├── create_database.py
├── db_config.py
├── sql_agent.py
├── requirements.txt
├── README.md
├── .env.example
│
├── data/
│   ├── departments.csv
│   ├── employees.csv
│   ├── projects.csv
│   └── project_assignments.csv
│
└── database/
    └── company.db
```

---

## File Explanation

### 1. `data/departments.csv`

Contains department master data.

Columns:

```text
department_id
department_name
```

Example departments:

```text
Engineering
Product
Data Science
Marketing
Sales
```

---

### 2. `data/employees.csv`

Contains fictional employee records.

Columns:

```text
employee_id
name
department_id
role
location
salary
experience_years
```

This table is connected to the `departments` table using `department_id`.

---

### 3. `data/projects.csv`

Contains fictional project records.

Columns:

```text
project_id
project_name
department_id
status
budget
```

This table is also connected to the `departments` table using `department_id`.

---

### 4. `data/project_assignments.csv`

Contains employee-to-project mapping data.

Columns:

```text
assignment_id
employee_id
project_id
hours_allocated
```

This table helps you practice SQL joins between employees and projects.

---

### 5. `create_database.py`

This file creates the SQLite database from the CSV files.

Run:

```bash
python create_database.py
```

It creates this database file:

```text
database/company.db
```

Tables created:

```text
departments
employees
projects
project_assignments
```

---

### 6. `db_config.py`

This file stores database connection logic.

For local SQLite practice, the database URL is:

```env
DATABASE_URL=sqlite:///database/company.db
```

Meaning:

- `sqlite` means SQLite database
- `database/company.db` points to the local database file
- No MySQL, PostgreSQL, or cloud database is needed

---

### 7. `sql_agent.py`

This file creates the LangChain SQL Agent.

Main components:

- `ChatGroq` for the Groq LLM
- `SQLDatabase` for SQLite connection
- `SQLDatabaseToolkit` for SQL tools
- `create_sql_agent` for creating the agent

The agent can:

- List tables
- Inspect schema
- Generate SQL
- Execute SQL
- Return a natural language answer

---

### 8. `app.py`

This is the Streamlit web app.

It provides:

- Database table preview
- Sample questions
- Custom question text box
- Answer display area

Run:

```bash
streamlit run app.py
```

---

### 9. `.env.example`

This is a sample environment file.

Copy it:

```bash
cp .env.example .env
```

Then add your Groq key:

```env
GROQ_API_KEY=your_actual_groq_key_here
DATABASE_URL=sqlite:///database/company.db
```

Do not share your `.env` file publicly.

---

## Setup Instructions

### Step 1: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Create `.env`

```bash
cp .env.example .env
```

Open `.env` and paste your Groq API key.

### Step 3: Create SQLite database

```bash
python create_database.py
```

### Step 4: Run Streamlit app

```bash
streamlit run app.py
```

---

## Example Questions

Try these questions inside the Streamlit app:

```text
Show all employees with their departments
```

```text
What is the average salary by department?
```

```text
Which project has the highest budget?
```

```text
Show project names with assigned employee names
```

```text
Who is allocated the most total hours?
```

```text
Count employees per department
```

---

## Database Relationships

```text
departments.department_id  -> employees.department_id
departments.department_id  -> projects.department_id
employees.employee_id      -> project_assignments.employee_id
projects.project_id        -> project_assignments.project_id
```

This helps you practice:

- SELECT queries
- WHERE filters
- GROUP BY
- ORDER BY
- JOIN
- Aggregations
- Natural language to SQL

---

## Important Notes

For learning purpose, keep using SQLite:

```env
DATABASE_URL=sqlite:///database/company.db
```

You do not need a cloud database URL.

You only need your Groq key in the `.env` file.

---

## Future Improvements

You can extend this project by adding:

- LangGraph workflow
- Chat history memory
- Charts using Plotly
- Upload CSV option
- Multiple database support
- Authentication
- SQL query display before execution
