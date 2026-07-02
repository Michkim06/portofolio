from flask import Blueprint, render_template, request, redirect, url_for, session
from Backend.db import get_db_connection

skills_bp = Blueprint("skills", __name__)


@skills_bp.route("/admin/skills", methods=["GET", "POST"])
def admin_skills():
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        level = request.form["level"]
        description = request.form["description"]

        cursor.execute(
            "INSERT INTO skills (name, level, description) VALUES (%s, %s, %s)",
            (name, level, description)
        )
        conn.commit()

        cursor.close()
        conn.close()

        return redirect(url_for("skills.admin_skills"))

    cursor.execute("SELECT * FROM skills ORDER BY id ASC")
    skills = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("admin/skills.html", skills=skills)


@skills_bp.route("/admin/skills/edit/<int:id>", methods=["GET", "POST"])
def edit_skill(id):
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        level = request.form["level"]
        description = request.form["description"]

        cursor.execute(
            "UPDATE skills SET name=%s, level=%s, description=%s WHERE id=%s",
            (name, level, description, id)
        )
        conn.commit()

        cursor.close()
        conn.close()

        return redirect(url_for("skills.admin_skills"))

    cursor.execute("SELECT * FROM skills WHERE id=%s", (id,))
    skill = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template("admin/skill_edit.html", skill=skill)


@skills_bp.route("/admin/skills/delete/<int:id>")
def delete_skill(id):
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM skills WHERE id=%s", (id,))
    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("skills.admin_skills"))