
from flask import Blueprint, render_template, request, redirect, url_for, flash
from email_validator import validate_email, EmailNotValidError
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models import User


auth = Blueprint("auth", __name__, url_prefix="/auth")


@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
        accepted_terms = request.form.get("terms")

        errors = []

        # Validate full name
        if len(full_name) < 2:
            errors.append("Please enter your full name.")

        # Validate email
        try:
            email = validate_email(
                email,
                check_deliverability=False
            ).normalized.lower()
        except EmailNotValidError:
            errors.append("Please enter a valid email address.")

        # Validate password
        if len(password) < 8:
            errors.append("Your password must contain at least 8 characters.")

        if password != confirm_password:
            errors.append("Your passwords do not match.")

        if not accepted_terms:
            errors.append("You must accept the terms to continue.")

        # Check whether the email is already registered
        if not errors and User.query.filter_by(email=email).first():
            errors.append("An account with this email already exists.")

        if errors:
            for error in errors:
                flash(error, "error")

            return render_template("auth/register.html"), 400

        # Create and save the new account
        user = User(
            full_name=full_name,
            email=email
        )
        user.set_password(password)

        try:
            db.session.add(user)
            db.session.commit()

        except IntegrityError:
            db.session.rollback()
            flash("This email address is already registered.", "error")
            return render_template("auth/register.html"), 409

        flash(
            "Your account has been created successfully. You can now sign in.",
            "success"
        )
        return redirect(url_for("auth.register"))

    return render_template("auth/register.html")
