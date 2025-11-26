from db.connection import get_connection

class TaskService:
    def create(self, task):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO tasks (title, description) VALUES (%s, %s) RETURNING *",
            (task['title'], task['description'])
        )
        result = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        return result

    def update(self, task_id, updates):
        conn = get_connection()
        cur = conn.cursor()

        # Obtener valores actuales si no vienen en el JSON
        cur.execute("SELECT title, description, status FROM tasks WHERE id=%s", (task_id,))
        current = cur.fetchone()

        title = updates.get('title', current['title'])
        description = updates.get('description', current['description'])
        status = updates.get('status', current['status'])

        cur.execute(
            "UPDATE tasks SET title=%s, description=%s, status=%s, updated_at=NOW() WHERE id=%s RETURNING *",
            (title, description, status, task_id)
        )
        result = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        return result

    def delete(self, task_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM tasks WHERE id=%s", (task_id,))
        conn.commit()
        cur.close()
        conn.close()

    def list(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM tasks ORDER BY id")
        result = cur.fetchall()
        cur.close()
        conn.close()
        return result
