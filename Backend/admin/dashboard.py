from flask import Blueprint, render_template, redirect, url_for, session

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/admin/dashboard")
def dashboard():
    if not session.get("admin"):
        return redirect(url_for("login.login"))

    return render_template("admin/dashboard.html")