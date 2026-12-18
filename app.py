import os
import pymysql
from flask import Flask, request, redirect, url_for

app = Flask(__name__)


def get_db_connection():
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "db"),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", "123456"),
        database=os.environ.get("DB_NAME", "de03db"),
        cursorclass=pymysql.cursors.DictCursor,
    )


@app.route("/", methods=["GET"])
def index():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, name FROM user ORDER BY id ASC")
            users = cursor.fetchall()
    finally:
        conn.close()

    rows = "".join(
        f"<tr><td>{u['id']}</td><td>{u['name']}</td></tr>" for u in users
    )
    return f"""
    <!DOCTYPE html>
    <html lang="vi">
      <head>
        <meta charset="utf-8">
        <title>De 04 (Repo de03) - Quan ly User</title>
        <style>
          body {{ font-family: Segoe UI, Arial, sans-serif; margin: 40px; background: #f8fafc; }}
          .card {{ background: #fff; padding: 24px; border-radius: 10px; max-width: 560px; box-shadow: 0 2px 10px rgba(0,0,0,.08); }}
          form {{ display: flex; gap: 10px; margin-bottom: 16px; }}
          input[type=text] {{ flex: 1; padding: 8px 12px; border: 1px solid #cbd5e1; border-radius: 6px; }}
          button {{ background: #1d4ed8; color: #fff; border: none; padding: 8px 16px; border-radius: 6px; cursor: pointer; }}
          table {{ border-collapse: collapse; width: 100%; margin-top: 8px; }}
          th, td {{ border: 1px solid #cbd5e1; padding: 10px; text-align: left; }}
          th {{ background-color: #1d4ed8; color: #fff; }}
        </style>
      </head>
      <body>
        <div class="card">
          <h2>Danh sach User (Table: user(id, name))</h2>
          <form method="POST" action="/add">
            <input type="text" name="name" placeholder="Nhap ten user moi...ca2" required>
            <button type="submit">Them User</button>
          </form>
          <table>
            <tr><th>ID</th><th>Name</th></tr>
            {rows}
          </table>
        </div>
      </body>
    </html>
    """


@app.route("/add", methods=["POST"])
def add_user():
    name = (request.form.get("name") or "").strip()
    if name:
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute("INSERT INTO user (name) VALUES (%s)", (name,))
            conn.commit()
        finally:
            conn.close()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
