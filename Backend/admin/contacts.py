from flask import Blueprint, render_template, redirect, url_for, session
from Backend.db import get_db_connection

contacts_bp = Blueprint("contacts", __name__)


@contacts_bp.route("/admin/contacts")
def admin_contacts():
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM contacts ORDER BY created_at DESC")
    contacts = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("admin/contacts.html", contacts=contacts)


@contacts_bp.route("/admin/contacts/delete/<int:id>")
def delete_contact(id):
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM contacts WHERE id=%s", (id,))
    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("contacts.admin_contacts"))