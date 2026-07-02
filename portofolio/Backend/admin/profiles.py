from flask import Blueprint, render_template, request, redirect, url_for, session
from Backend.db import get_db_connection

profiles_bp = Blueprint("profiles", __name__)


@profiles_bp.route("/admin/profiles", methods=["GET", "POST"])
def admin_profiles():
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        title = request.form["title"]
        description = request.form["description"]
        email = request.form["email"]
        phone = request.form["phone"]
        address = request.form["address"]
        image_url = request.form["image_url"]

        cursor.execute(
            """
            INSERT INTO profiles 
            (name, title, description, email, phone, address, image_url)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """,
            (name, title, description, email, phone, address, image_url)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for("profiles.admin_profiles"))

    cursor.execute("SELECT * FROM profiles")
    profiles = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("admin/profiles.html", profiles=profiles)


@profiles_bp.route("/admin/profiles/edit/<int:id>", methods=["GET", "POST"])
def edit_profile(id):
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        title = request.form["title"]
        description = request.form["description"]
        email = request.form["email"]
        phone = request.form["phone"]
        address = request.form["address"]
        image_url = request.form["image_url"]

        cursor.execute(
            """
            UPDATE profiles 
            SET name=%s, title=%s, description=%s, email=%s, phone=%s, address=%s, image_url=%s
            WHERE id=%s
            """,
            (name, title, description, email, phone, address, image_url, id)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for("profiles.admin_profiles"))

    cursor.execute("SELECT * FROM profiles WHERE id=%s", (id,))
    profile = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template("admin/profile_edit.html", profile=profile)


@profiles_bp.route("/admin/profiles/delete/<int:id>")
def delete_profile(id):
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM profiles WHERE id=%s", (id,))
    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("profiles.admin_profiles"))