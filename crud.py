import sqlite3

db = "tasks.db"

def init_db():
    with sqlite3.connect(db) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL
            )
        """
        )
        conn.commit()


def create_task(title):
    with sqlite3.connect(db) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
        conn.commit()

def get_tasks():
    with sqlite3.connect(db) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, title FROM tasks")
        tasks = cursor.fetchall()

        print("список задач:")
        for task_id, title in tasks:
            print(f"[{task_id}] {title}")
        return tasks


def delete_task(task_id):
    with sqlite3.connect(db) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()

if __name__ == "__main__":
    init_db()
    create_task("task 1")
    create_task("task 2")
    create_task("task 3")
    get_tasks()
    delete_task(2)
    get_tasks()
