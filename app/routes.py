from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Friend
from datetime import datetime
bp = Blueprint("main", __name__)
from datetime import datetime
from app.models import Friend

# @bp.route("/add", methods=["GET", "POST"])
# def add_friend():
#     if request.method == "POST":
#         birthday_str = request.form.get("birthday")
#         birthday = datetime.strptime(birthday_str, "%Y-%m-%d").date()

@bp.route("/")
def home():
    return render_template("index.html")


@bp.route("/add", methods=["GET", "POST"])
def add_friend():
    if request.method == "POST":
        try:
            name = request.form.get("name")
            email = request.form.get("email")
            phone = request.form.get("phone")
            birthday_str = request.form.get("birthday")
            message = request.form.get("message")
            # Validation
            if not all([name, email, phone, birthday_str]):
                flash("All fields are required!", "danger")
                return redirect(url_for("main.add_friend"))

            # Convert string date to Python date
            birthday = datetime.strptime(
                birthday_str,
                "%Y-%m-%d"
            ).date()

            # Check duplicate email
            existing = Friend.query.filter_by(email=email).first()

            if existing:
                flash("Email already exists!", "warning")
                return redirect(url_for("main.add_friend"))

            # Create database object
            friend = Friend(
                name=name,
                email=email,
                phone=phone,
                birthday=birthday,
                message=message
            )

            # Save into PostgreSQL
            db.session.add(friend)
            db.session.commit()

            flash(
                "Friend added successfully!",
                "success"
            )

            # After saving go to Home page
            return redirect(
                url_for("main.home")
            )

        except Exception as e:
            db.session.rollback()
            print("ACTUAL ERROR:", e)
            flash(
                "Error adding friend!",
                "danger"
            )

            return redirect(
                url_for("main.add_friend")
            )
    return render_template("add_friend.html")
    
# @bp.route("/friends")
# def friends():
#     all_friends = Friend.query.all()
#     return render_template("friends.html", friends=all_friends)

@bp.route("/friends")
def friends():
    search = request.args.get("search")

    query = Friend.query

    if search:
        query = query.filter(
            or_(
                Friend.name.ilike(f"%{search}%"),
                Friend.email.ilike(f"%{search}%"),
                Friend.phone.ilike(f"%{search}%")
            )
        )

    friends = query.all()

    return render_template("friends.html", friends=friends)

@bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_friend(id):

    friend = Friend.query.get_or_404(id)

    if request.method == "POST":

        friend.name = request.form.get("name")
        friend.email = request.form.get("email")
        friend.phone = request.form.get("phone")

        birthday_str = request.form.get("birthday")

        friend.birthday = datetime.strptime(
            birthday_str,
            "%Y-%m-%d"
        ).date()

        friend.message = request.form.get("message")

        db.session.commit()

        flash("Friend updated successfully!", "success")

        return redirect(url_for("main.friends"))

    return render_template(
        "edit_friend.html",
        friend=friend
    )

@bp.route("/delete/<int:id>")
def delete_friend(id):
    friend = Friend.query.get_or_404(id)
    friend_name = friend.name

    db.session.delete(friend)
    db.session.commit()

    flash(f"{friend_name} data was deleted successfully!", "success")

    # ✅ Use next parameter (safe redirect)
    next_page = request.args.get("next")

    return redirect(next_page or url_for("main.friends"))
############################################################################################

from datetime import date, timedelta
from sqlalchemy import or_

@bp.route("/dashboard")
def dashboard():
    today = date.today()
    next_week = today + timedelta(days=7)

    # Total friends
    total_friends = Friend.query.count()

    # Today's birthdays
    todays_birthdays = Friend.query.filter(
        db.extract('month', Friend.birthday) == today.month,
        db.extract('day', Friend.birthday) == today.day
    ).all()

    # Upcoming birthdays
    upcoming_friends = Friend.query.all()

    upcoming = []
    for friend in upcoming_friends:
        next_bday = friend.birthday.replace(year=today.year)

        if next_bday < today:
            next_bday = next_bday.replace(year=today.year + 1)

        days_remaining = (next_bday - today).days

        if days_remaining <= 7:
            upcoming.append((friend, days_remaining))

    # Sort by nearest birthday
    upcoming.sort(key=lambda x: x[1])

    return render_template(
        "dashboard.html",
        total_friends=total_friends,
        todays_birthdays=todays_birthdays,
        upcoming=upcoming
    )

# from flask import Blueprint

# main_bp = Blueprint("main", __name__)

# @main_bp.route("/")
# def home():
#     return "Home Working ✅"

# @main_bp.route("/dashboard")
# def dashboard():
#     return "Dashboard Working ✅"