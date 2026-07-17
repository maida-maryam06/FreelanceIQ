from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user,
)

from config import Config
from models import db, bcrypt, User, Calculation
from benchmarks import SKILL_CATEGORIES, EXPERIENCE_LEVELS, compare_to_market
from exchange import get_usd_to_pkr_rate


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    bcrypt.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = "login"
    login_manager.login_message_category = "error"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # ---------- Public pages ----------

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/register", methods=["GET", "POST"])
    def register():
        if current_user.is_authenticated:
            return redirect(url_for("calculator"))

        if request.method == "POST":
            username = request.form.get("username", "").strip()
            email = request.form.get("email", "").strip().lower()
            password = request.form.get("password", "")

            if not username or not email or not password:
                flash("All fields are required.", "error")
                return render_template("register.html")

            if len(password) < 6:
                flash("Password must be at least 6 characters.", "error")
                return render_template("register.html")

            if User.query.filter_by(username=username).first():
                flash("That username is already taken.", "error")
                return render_template("register.html")

            if User.query.filter_by(email=email).first():
                flash("An account with that email already exists.", "error")
                return render_template("register.html")

            user = User(username=username, email=email)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()

            login_user(user)
            flash("Account created. Welcome to FreelanceIQ!", "success")
            return redirect(url_for("calculator"))

        return render_template("register.html")

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for("calculator"))

        if request.method == "POST":
            email = request.form.get("email", "").strip().lower()
            password = request.form.get("password", "")

            user = User.query.filter_by(email=email).first()
            if user and user.check_password(password):
                login_user(user)
                flash(f"Welcome back, {user.username}.", "success")
                next_page = request.args.get("next")
                return redirect(next_page or url_for("calculator"))

            flash("Invalid email or password.", "error")

        return render_template("login.html")

    @app.route("/logout")
    @login_required
    def logout():
        logout_user()
        flash("You've been logged out.", "success")
        return redirect(url_for("index"))

    # ---------- Feature 1 + 2: Calculator (with live exchange rate) ----------

    @app.route("/calculator", methods=["GET", "POST"])
    @login_required
    def calculator():
        result = None
        comparison = None

        if request.method == "POST":
            try:
                skill_category = request.form["skill_category"]
                experience_level = request.form["experience_level"]
                monthly_income_target = float(request.form["monthly_income_target"])
                monthly_expenses = float(request.form["monthly_expenses"])
                hours_per_week = float(request.form["hours_per_week"])
                weeks_per_year = float(request.form["weeks_per_year"])

                if hours_per_week <= 0 or weeks_per_year <= 0:
                    raise ValueError("Hours and weeks must be greater than zero.")

                annual_target_pkr = (monthly_income_target + monthly_expenses) * 12
                annual_billable_hours = hours_per_week * weeks_per_year
                hourly_rate_pkr = annual_target_pkr / annual_billable_hours
                project_rate_pkr = hourly_rate_pkr * 40  # typical 40-hour project baseline

                usd_to_pkr, live = get_usd_to_pkr_rate(Config.EXCHANGE_RATE_API_URL)
                hourly_rate_usd = hourly_rate_pkr / usd_to_pkr

                comparison = compare_to_market(hourly_rate_pkr, skill_category, experience_level)

                calc = Calculation(
                    user_id=current_user.id,
                    skill_category=skill_category,
                    experience_level=experience_level,
                    monthly_income_target_pkr=monthly_income_target,
                    monthly_expenses_pkr=monthly_expenses,
                    working_hours_per_week=hours_per_week,
                    billable_weeks_per_year=weeks_per_year,
                    hourly_rate_pkr=hourly_rate_pkr,
                    hourly_rate_usd=hourly_rate_usd,
                    project_rate_pkr=project_rate_pkr,
                    exchange_rate_used=usd_to_pkr,
                )
                db.session.add(calc)
                db.session.commit()

                result = calc.to_dict()
                result["exchange_rate_live"] = live

            except (KeyError, ValueError) as e:
                flash(f"Please check your inputs: {e}", "error")

        return render_template(
            "calculator.html",
            skill_categories=SKILL_CATEGORIES,
            experience_levels=EXPERIENCE_LEVELS,
            result=result,
            comparison=comparison,
        )

    # ---------- Feature 3: Market comparison (standalone view) ----------

    @app.route("/compare")
    def compare():
        from benchmarks import MARKET_RATES_PKR

        return render_template(
            "compare.html",
            skill_categories=SKILL_CATEGORIES,
            experience_levels=EXPERIENCE_LEVELS,
            market_rates=MARKET_RATES_PKR,
        )

    # ---------- Feature 4: History / dashboard ----------

    @app.route("/history")
    @login_required
    def history():
        calcs = (
            Calculation.query.filter_by(user_id=current_user.id)
            .order_by(Calculation.created_at.desc())
            .all()
        )
        return render_template("history.html", calculations=calcs)

    @app.route("/history/<int:calc_id>/delete", methods=["POST"])
    @login_required
    def delete_calculation(calc_id):
        calc = Calculation.query.get_or_404(calc_id)
        if calc.user_id != current_user.id:
            flash("You can't delete someone else's calculation.", "error")
            return redirect(url_for("history"))

        db.session.delete(calc)
        db.session.commit()
        flash("Calculation deleted.", "success")
        return redirect(url_for("history"))

    # ---------- Small JSON endpoint used by the frontend JS ----------

    @app.route("/api/exchange-rate")
    def api_exchange_rate():
        rate, live = get_usd_to_pkr_rate(Config.EXCHANGE_RATE_API_URL)
        return jsonify({"usd_to_pkr": rate, "live": live})

    return app


app = create_app()

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
