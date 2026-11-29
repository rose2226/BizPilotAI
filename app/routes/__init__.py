
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from email_validator import validate_email, EmailNotValidError
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models import User
from flask import Blueprint

auth = Blueprint("auth", __name__, url_prefix="/auth")


# =========================
# REGISTRATION
# =========================
@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
        accepted_terms = request.form.get("terms")

        errors = []

        if len(full_name) < 2:
            errors.append("Please enter your full name.")

        try:
            email = validate_email(
                email,
                check_deliverability=False
            ).normalized.lower()
        except EmailNotValidError:
            errors.append("Please enter a valid email address.")

        if len(password) < 8:
            errors.append("Your password must contain at least 8 characters.")

        if password != confirm_password:
            errors.append("Your passwords do not match.")

        if not accepted_terms:
            errors.append("You must accept the terms to continue.")

        if not errors and User.query.filter_by(email=email).first():
            errors.append("An account with this email already exists.")

        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("auth/register.html"), 400

        user = User(full_name=full_name, email=email)
        user.set_password(password)

        try:
            db.session.add(user)
            db.session.commit()

        except IntegrityError:
            db.session.rollback()
            flash("This email address is already registered.", "error")
            return render_template("auth/register.html"), 409

        flash("Your account has been created successfully. Please sign in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")


# =========================
# LOGIN
# =========================
@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        remember = request.form.get("remember") == "on"

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            login_user(user, remember=remember)
            flash(f"Welcome back, {user.full_name}!", "success")
            return redirect(url_for("auth.dashboard"))

        flash("Invalid email or password. Please try again.", "error")

    return render_template("auth/login.html")


# =========================
# DASHBOARD (PROTECTED)
# =========================
@auth.route("/dashboard")
@login_required
def dashboard():
    return render_template("auth/dashboard.html")


# =========================
# LOGOUT
# =========================
@auth.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have been logged out successfully.", "success")
    return redirect(url_for("auth.login"))
