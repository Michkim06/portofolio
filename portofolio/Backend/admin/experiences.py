from flask import Blueprint, render_template, request, redirect, url_for, session
from Backend.db import get_db_connection

experiences_bp = Blueprint("experiences", __name__)


@experiences_bp.route("/admin/experiences", methods=["GET", "POST"])
def admin_experiences():
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        title = request.form["title"]
        company = request.form["company"]
        start_date = request.form["start_date"]
        end_date = request.form["end_date"]
        description = request.form["description"]

        cursor.execute(
            """
            INSERT INTO experiences 
            (title, company, start_date, end_date, description)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (title, company, start_date, end_date, description)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for("experiences.admin_experiences"))

    cursor.execute("SELECT * FROM experiences ORDER BY id ASC")
    experiences = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("admin/experiences.html", experiences=experiences)


@experiences_bp.route("/admin/experiences/edit/<int:id>", methods=["GET", "POST"])
def edit_experience(id):
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        title = request.form["title"]
        company = request.form["company"]
        start_date = request.form["start_date"]
        end_date = request.form["end_date"]
        description = request.form["description"]

        cursor.execute(
            """
            UPDATE experiences 
            SET title=%s, company=%s, start_date=%s, end_date=%s, description=%s
            WHERE id=%s
            """,
            (title, company, start_date, end_date, description, id)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for("experiences.admin_experiences"))

    cursor.execute("SELECT * FROM experiences WHERE id=%s", (id,))
    experience = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template("admin/experience_edit.html", experience=experience)


@experiences_bp.route("/admin/experiences/delete/<int:id>")
def delete_experience(id):
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM experiences WHERE id=%s", (id,))
    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("experiences.admin_experiences"))