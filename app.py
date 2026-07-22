from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from datetime import datetime
import os

app = Flask(__name__)

# ==============================
# Configuration
# ==============================
app.config['SECRET_KEY'] = 'visionforge_secret_key'

# Change username/password according to your MySQL
app.config['SQLALCHEMY_DATABASE_URI'] = \
    'mysql+pymysql://root:password@localhost/visionforge'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

db = SQLAlchemy(app)

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

# ==============================
# Database Models
# ==============================

class User(UserMixin, db.Model):

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    full_name = db.Column(db.String(150))

    email = db.Column(db.String(150), unique=True)

    password = db.Column(db.String(255))

    role = db.Column(db.String(20), default="user")

    bio = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Service(db.Model):

    __tablename__ = "services"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(150))

    description = db.Column(db.Text)

    price = db.Column(db.Integer)


class Booking(db.Model):

    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    service_id = db.Column(db.Integer, db.ForeignKey("services.id"))

    booking_date = db.Column(db.DateTime, default=datetime.utcnow)

    status = db.Column(db.String(50), default="Pending")


class Portfolio(db.Model):

    __tablename__ = "portfolio"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    title = db.Column(db.String(200))

    description = db.Column(db.Text)

    image = db.Column(db.String(255))

# ==============================
# Login Loader
# ==============================

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ==============================
# Routes
# ==============================

@app.route("/")
def home():

    services = Service.query.all()

    return render_template(
        "index.html",
        services=services
    )


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]

        email = request.form["email"]

        password = generate_password_hash(
            request.form["password"]
        )

        if User.query.filter_by(email=email).first():

            flash("Email already exists", "danger")

            return redirect(url_for("register"))

        user = User(
            full_name=fullname,
            email=email,
            password=password
        )

        db.session.add(user)

        db.session.commit()

        flash("Registration Successful", "success")

        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]

        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):

            login_user(user)

            flash("Login Successful", "success")

            return redirect(url_for("dashboard"))

        flash("Invalid Credentials", "danger")

    return render_template("login.html")


@app.route("/dashboard")
@login_required
def dashboard():

    bookings = Booking.query.filter_by(
        user_id=current_user.id
    ).all()

    portfolio = Portfolio.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template(
        "dashboard.html",
        bookings=bookings,
        portfolio=portfolio
    )


@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash("Logged out successfully.", "success")

    return redirect(url_for("home"))

# ==============================
# Create Database
# ==============================

@app.cli.command("init-db")
def init_db():

    db.create_all()

    print("Database Created Successfully")

# ==============================
# Run
# ==============================

if __name__ == "__main__":

    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)

    app.run(
        debug=True
    )
