from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from flask_bcrypt import Bcrypt

db = SQLAlchemy()
bcrypt = Bcrypt()


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    calculations = db.relationship(
        "Calculation", backref="user", lazy=True, cascade="all, delete-orphan"
    )

    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)


class Calculation(db.Model):
    __tablename__ = "calculations"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    skill_category = db.Column(db.String(80), nullable=False)
    experience_level = db.Column(db.String(30), nullable=False)
    monthly_income_target_pkr = db.Column(db.Float, nullable=False)
    monthly_expenses_pkr = db.Column(db.Float, nullable=False)
    working_hours_per_week = db.Column(db.Float, nullable=False)
    billable_weeks_per_year = db.Column(db.Float, nullable=False)

    hourly_rate_pkr = db.Column(db.Float, nullable=False)
    hourly_rate_usd = db.Column(db.Float, nullable=False)
    project_rate_pkr = db.Column(db.Float, nullable=False)
    exchange_rate_used = db.Column(db.Float, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "skill_category": self.skill_category,
            "experience_level": self.experience_level,
            "monthly_income_target_pkr": self.monthly_income_target_pkr,
            "monthly_expenses_pkr": self.monthly_expenses_pkr,
            "working_hours_per_week": self.working_hours_per_week,
            "billable_weeks_per_year": self.billable_weeks_per_year,
            "hourly_rate_pkr": round(self.hourly_rate_pkr, 2),
            "hourly_rate_usd": round(self.hourly_rate_usd, 2),
            "project_rate_pkr": round(self.project_rate_pkr, 2),
            "exchange_rate_used": self.exchange_rate_used,
            "created_at": self.created_at.strftime("%Y-%m-%d %H:%M"),
        }
