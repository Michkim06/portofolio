from flask import Blueprint, render_template
from Backend.db import get_db_connection

home_bp = Blueprint("home", __name__)


@home_bp.route("/")
def home():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM profiles LIMIT 1")
    profile = cursor.fetchone()

    cursor.execute("SELECT * FROM skills")
    skills = cursor.fetchall()

    cursor.execute("SELECT * FROM experiences")
    experiences = cursor.fetchall()

    cursor.execute("SELECT * FROM projects")
    projects = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "main/index.html",
        profile=profile,
        skills=skills,
        experiences=experiences,
        projects=projects
    )


@home_bp.route("/test-db")
def test_db():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT DATABASE() AS database_name")
        result = cursor.fetchone()

        cursor.close()
        conn.close()

        return f"Koneksi database berhasil! Database yang digunakan: {result['database_name']}"

    except Exception as e:
        return f"Koneksi database gagal: {e}"