import sqlite3
from app.services.memory_service import set_last_task

DB_NAME = "tasks.db"


# ----------------------------
# Database Connection
# ----------------------------
def get_connection():

    conn = sqlite3.connect(DB_NAME, check_same_thread=False, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


# ----------------------------
# Initialize Database
# ----------------------------
def init_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL,
        due_date TEXT,
        completed INTEGER DEFAULT 0
    )
    """
    )

    conn.commit()
    conn.close()


# ----------------------------
# Create Task
# ----------------------------
def create_task(data):

    task = data.get("task")
    due_date = data.get("due_date")

    if not task:
        return {"error": "Task cannot be empty"}

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO tasks(task, due_date) VALUES (?, ?)", (task, due_date))

    task_id = cursor.lastrowid

    conn.commit()
    conn.close()

    # store memory for conversation context
    set_last_task(task_id, task)

    return {
        "id": task_id,
        "task": task,
        "due_date": due_date,
        "completed": 0,
        "message": "Task created successfully",
    }


# ----------------------------
# Get All Tasks
# ----------------------------
def get_tasks():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, task, due_date, completed FROM tasks ORDER BY id DESC")

    rows = cursor.fetchall()

    conn.close()

    tasks = [
        {
            "id": row["id"],
            "task": row["task"],
            "due_date": row["due_date"],
            "completed": row["completed"],
        }
        for row in rows
    ]

    return tasks


# ----------------------------
# Update Task
# ----------------------------
def update_task(task_id, new_task):

    if not task_id:
        return {"error": "Task id required"}

    if not new_task:
        return {"error": "New task text required"}

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, task, due_date, completed FROM tasks WHERE id=?", (task_id,)
    )

    task = cursor.fetchone()

    if not task:
        conn.close()
        return {"error": "Task not found"}

    cursor.execute("UPDATE tasks SET task=? WHERE id=?", (new_task, task_id))

    if cursor.rowcount == 0:
        conn.close()
        return {"error": "Task not found"}

    conn.commit()
    conn.close()

    # update memory
    set_last_task(task_id, new_task)

    return {
        "message": "Task updated successfully",
        "task_id": task_id,
        "updated_task": new_task,
    }


# ----------------------------
# Delete Task
# ----------------------------
def delete_task(task_id):

    if not task_id:
        return {"error": "Task id required"}

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id=?", (task_id,))

    task = cursor.fetchone()

    if not task:
        conn.close()
        return {"error": "Task not found"}

    cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))

    if cursor.rowcount == 0:
        conn.close()
        return {"error": "Task not found"}

    conn.commit()
    conn.close()

    return {"message": "Task deleted successfully", "task_id": task_id}


# ----------------------------
# Complete Task
# ----------------------------
def complete_task(task_id):

    if not task_id:
        return {"error": "Task id required"}

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id=?", (task_id,))

    task = cursor.fetchone()

    if not task:
        conn.close()
        return {"error": "Task not found"}

    cursor.execute("UPDATE tasks SET completed=1 WHERE id=?", (task_id,))

    if cursor.rowcount == 0:
        conn.close()
        return {"error": "Task not found"}

    conn.commit()
    conn.close()

    return {"message": f"Task {task_id} completed", "task_id": task_id}


# ----------------------------
# Search Tasks
# ----------------------------
def search_tasks(query):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, task, due_date, completed FROM tasks WHERE task LIKE ?",
        (f"%{query}%",),
    )

    rows = cursor.fetchall()
    conn.close()

    tasks = [
        {
            "id": row["id"],
            "task": row["task"],
            "due_date": row["due_date"],
            "completed": row["completed"],
        }
        for row in rows
    ]

    return tasks


# ----------------------------
# Get Completed Tasks
# ----------------------------
def get_completed_tasks():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, task, due_date, completed FROM tasks WHERE completed=1 ORDER BY id DESC"
    )

    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "id": row["id"],
            "task": row["task"],
            "due_date": row["due_date"],
            "completed": row["completed"],
        }
        for row in rows
    ]


# ----------------------------
# Get Pending Tasks
# ----------------------------
def get_pending_tasks():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, task, due_date, completed FROM tasks WHERE completed=0 ORDER BY id DESC"
    )

    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "id": row["id"],
            "task": row["task"],
            "due_date": row["due_date"],
            "completed": row["completed"],
        }
        for row in rows
    ]
