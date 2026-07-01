from flask import Blueprint, render_template, request, redirect, url_for, session
from config import Config

login_bp = Blueprint("login", __name__)


@login_bp.route("/admin/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == Config.ADMIN_USERNAME and password == Config.ADMIN_PASSWORD:
            session["admin"] = True
            return redirect(url_for("dashboard.dashboard"))

        return render_template("admin/login.html", error="Username atau password salah")

    return render_template("admin/login.html")


@login_bp.route("/admin/logout")
def logout():
    session.clear()
    return redirect(url_for("login.login"))