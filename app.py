import os
import sqlite3
from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL", "")
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

SQLITE_PATH = "users.db"

HTML = """
<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <title>Danh sách User</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 40px; }
    form { margin-bottom: 16px; }
    input { padding: 6px 10px; }
    button { padding: 6px 12px; cursor: pointer; }
    table { border-collapse: collapse; width: 420px; }
    th, td { border: 1px solid #ccc; padding: 8px 12px; text-align: left; }
    th { background: #f2f2f2; }
  </style>
</head>
<body>
  <h2>Danh sách User ({{ db_type }})</h2>
  <form method="post" action="/add">
    <input type="text" name="name" placeholder="Nhập tên user..." required>
    <button type="submit">Thêm User</button>
  </form>
  <table>
    <tr><th>ID</th><th>Name</th></tr>
    {% for u in users %}
    <tr><td>{{ u[0] }}</td><td>{{ u[1] }}</td></tr>
    {% endfor %}
  </table>
</body>
</html>
"""

def get_conn():
    if DATABASE_URL:
        import psycopg2
        return psycopg2.connect(DATABASE_URL), "PostgreSQL"
    return sqlite3.connect(SQLITE_PATH), "SQLite"

def init_db():
    conn, db_type = get_conn()
    try:
        cur = conn.cursor()
        if db_type == "PostgreSQL":
            cur.execute('''
                CREATE TABLE IF NOT EXISTS "user" (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL
                );
            ''')
        else:
            cur.execute('''
                CREATE TABLE IF NOT EXISTS "user" (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL
                );
            ''')
        cur.execute('SELECT COUNT(*) FROM "user";')
        if cur.fetchone()[0] == 0:
            sql = (
                'INSERT INTO "user" (name) VALUES (%s);'
                if db_type == "PostgreSQL"
                else 'INSERT INTO "user" (name) VALUES (?);'
            )
            cur.execute(sql, ("Nguyen Van A",))
            cur.execute(sql, ("Tran Thi B",))
        conn.commit()
    finally:
        conn.close()

@app.route("/")
def index():
    init_db()
    conn, db_type = get_conn()
    try:
        cur = conn.cursor()
        cur.execute('SELECT id, name FROM "user" ORDER BY id;')
        users = cur.fetchall()
    finally:
        conn.close()
    return render_template_string(HTML, users=users, db_type=db_type)

@app.route("/add", methods=["POST"])
def add_user():
    name = request.form.get("name", "").strip()
    if name:
        init_db()
        conn, db_type = get_conn()
        try:
            cur = conn.cursor()
            sql = (
                'INSERT INTO "user" (name) VALUES (%s);'
                if db_type == "PostgreSQL"
                else 'INSERT INTO "user" (name) VALUES (?);'
            )
            cur.execute(sql, (name,))
            conn.commit()
        finally:
            conn.close()
    return redirect("/")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
