from flask import Blueprint, request, redirect, url_for
from Backend.db import get_db_connection
from config import Config
import resend

contact_bp = Blueprint("contact", __name__)


@contact_bp.route("/contact", methods=["POST"])
def contact():
    name = request.form["name"]
    email = request.form["email"]
    subject = request.form["subject"]
    message = request.form["message"]

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO contacts (name, email, subject, message)
        VALUES (%s, %s, %s, %s)
        """,
        (name, email, subject, message)
    )

    conn.commit()
    cursor.close()
    conn.close()

    params = {
        "from": Config.RESEND_FROM_EMAIL,
        "to": [Config.RESEND_TO_EMAIL],
        "subject": f"Pesan Portofolio: {subject}",
        "html": f"""
            <h2>Pesan Baru dari Website Portofolio</h2>
            <p><strong>Nama:</strong> {name}</p>
            <p><strong>Email:</strong> {email}</p>
            <p><strong>Subjek:</strong> {subject}</p>
            <p><strong>Pesan:</strong></p>
            <p>{message}</p>
        """
    }

    resend.Emails.send(params)

    return redirect(url_for("home.home"))