from flask import Blueprint, render_template, request, redirect, url_for, session
from Backend.db import get_db_connection
import cloudinary.uploader

projects_bp = Blueprint("projects", __name__)


@projects_bp.route("/admin/projects", methods=["GET", "POST"])
def admin_projects():
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        project_link = request.form["project_link"]

        image_url = request.form.get("image_url", "")

        image_file = request.files.get("image")
        if image_file and image_file.filename != "":
            upload_result = cloudinary.uploader.upload(
                image_file,
                folder="portfolio_projects"
            )
            image_url = upload_result["secure_url"]

        cursor.execute(
            """
            INSERT INTO projects 
            (title, description, image_url, project_link)
            VALUES (%s, %s, %s, %s)
            """,
            (title, description, image_url, project_link)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for("projects.admin_projects"))

    cursor.execute("SELECT * FROM projects")
    projects = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("admin/projects.html", projects=projects)


@projects_bp.route("/admin/projects/edit/<int:id>", methods=["GET", "POST"])
def edit_project(id):
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM projects WHERE id=%s", (id,))
    project = cursor.fetchone()

    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        project_link = request.form["project_link"]

        image_url = request.form.get("image_url", "")

        image_file = request.files.get("image")
        if image_file and image_file.filename != "":
            upload_result = cloudinary.uploader.upload(
                image_file,
                folder="portfolio_projects"
            )
            image_url = upload_result["secure_url"]

        cursor.execute(
            """
            UPDATE projects 
            SET title=%s, description=%s, image_url=%s, project_link=%s
            WHERE id=%s
            """,
            (title, description, image_url, project_link, id)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for("projects.admin_projects"))

    cursor.close()
    conn.close()

    return render_template("admin/project_edit.html", project=project)


@projects_bp.route("/admin/projects/delete/<int:id>")
def delete_project(id):
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM projects WHERE id=%s", (id,))
    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("projects.admin_projects"))