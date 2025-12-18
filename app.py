from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("tasks.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create DB
with get_db() as db:
    db.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            completed INTEGER DEFAULT 0
        )
    """)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/tasks", methods=["GET"])
def get_tasks():
    db = get_db()
    tasks = db.execute("SELECT * FROM tasks").fetchall()
    return jsonify([dict(t) for t in tasks])

@app.route("/tasks", methods=["POST"])
def add_task():
    name = request.json["name"]
    db = get_db()
    db.execute("INSERT INTO tasks (name) VALUES (?)", (name,))
    db.commit()
    return jsonify(success=True)

@app.route("/tasks/<int:id>/toggle", methods=["PUT"])
def toggle_task(id):
    db = get_db()
    db.execute(
        "UPDATE tasks SET completed = NOT completed WHERE id=?",
        (id,)
    )
    db.commit()
    return jsonify(success=True)

@app.route("/tasks/<int:id>", methods=["DELETE"])
def delete_task(id):
    db = get_db()
    db.execute("DELETE FROM tasks WHERE id=?", (id,))
    db.commit()
    return jsonify(success=True)

if __name__ == "__main__":
    app.run(debug=True)
