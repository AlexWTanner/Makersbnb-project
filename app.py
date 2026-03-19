import os
from flask import Flask, request, render_template, redirect, session
from lib.database_connection import get_flask_database_connection
from lib.database_connection import DatabaseConnection
from lib.booking_repository import BookingRepository
from lib.user_repository import UserRepository
from werkzeug.security import generate_password_hash, check_password_hash
from lib.listing_repository import ListingRepository
from lib.listing import Listing
# Create a new Flask app
app = Flask(__name__)
app.secret_key = "VolcanoSecret"
# connection = DatabaseConnection
# connection.connect(app)
# user_repo = UserRepository(connection)


# == Your Routes Here ==

@app.route("/", methods=["GET"])
def get_signup():
    return render_template("signup.html")

@app.route("/", methods=["POST"])
def post_signup():
    connection = get_flask_database_connection(app)
    user_repo = UserRepository(connection)
    first_name = request.form["first_name"]
    last_name = request.form["last_name"]
    email = request.form["email"]
    password = request.form["password"]

    password_hash = generate_password_hash(password)

    user_repo.create(first_name, last_name, email, password_hash)

    user = user_repo.find_by_email(email)
    session["user_id"] = user["id"]

    return redirect("/listings")

@app.route("/login", methods=["GET"])
def get_login():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def post_login():
    connection = get_flask_database_connection(app)
    user_repo = UserRepository(connection)
    email = request.form["email"]
    password = request.form["password"]

    user = user_repo.find_by_email(email)

    if user and check_password_hash(user["password"], password):
        session["user_id"] = user["id"]
        return redirect("/listings")
    
    return render_template("login.html", error="Invalid email or password, sign up instead")

@app.route('/listings', methods=['GET'])
def get_listings():
    connection = get_flask_database_connection(app)
    repository = ListingRepository(connection)
    listings = repository.all()
    return render_template("home.html", listings=listings)


@app.route("/listings/<int:id>")
def get_single_listing(id):
    connection = get_flask_database_connection(app)
    repository = ListingRepository(connection)
    listing = repository.find(id)
    return render_template("show.html", listing=listing)

@app.route("/listings/new", methods=["GET"])
def get_new_listing():
    if "user_id" not in session:
        return redirect("/login")
    return render_template("new.html")

@app.route('/listings', methods=['POST'])
def create_listing():
    if "user_id" not in session:
        return redirect("/login")

    connection = get_flask_database_connection(app)
    repository = ListingRepository(connection)

    name = request.form['name']
    description = request.form['description']
    price_per_night = request.form['price_per_night']
    available_from = request.form['available_from']
    available_to = request.form['available_to']


    if not name or not description or not price_per_night or not available_from or not available_to:
        return render_template("new.html", error ="Required field is missing!")

    listing = Listing(
        None, 
        name, 
        description, 
        price_per_night, 
        available_from, 
        available_to,
        session["user_id"]
    )
    repository.create(listing)
    return redirect(f"/listings/{listing.id}")
    
@app.route("/confirmation", methods=["GET"])
def get_confirmation():
    return render_template("confirmation.html")

@app.route("/listings/<int:id>/book", methods=["POST"])
def request_booking(id):
    if "user_id" not in session:
        return redirect("/login")
        
    connection = get_flask_database_connection(app)

    listing_repo = ListingRepository(connection)
    booking_repo = BookingRepository(connection)

    listing = listing_repo.find(id)

    booking_date = request.form.get("booking_date")
    user_id = session["user_id"]

    existing = booking_repo.find_confirmed_booking(id, booking_date)

    if len(existing) > 0:
        return "This date is already booked"
    
    booking_repo.create(user_id, id, booking_date, "pending")

    return redirect("/confirmation")

@app.route("/pending-bookings", methods=["GET"])
def pending_bookings():
    if "user_id" not in session:
        return redirect("/login")

    connection = get_flask_database_connection(app)
    booking_repo = BookingRepository(connection)

    user_id = session["user_id"]

    bookings = booking_repo.find_pending_for_host(user_id)

    return render_template("pending_bookings.html", bookings=bookings)

@app.route("/bookings/<int:id>/approve", methods=["POST"])
def approve_booking(id):
    connection = get_flask_database_connection(app)
    booking_repo = BookingRepository(connection)

    booking_repo.update_status(id, "confirmed")

    return redirect("/pending-bookings")

@app.route("/bookings/<int:id>/reject", methods=["POST"])
def reject_booking(id):
    connection = get_flask_database_connection(app)
    booking_repo = BookingRepository(connection)

    booking_repo.update_status(id, "rejected")

    return redirect("/pending-bookings")

# GET /index
# Returns the homepage
# Try it:
#   ; open http://localhost:5001/index
# @app.route('/index', methods=['GET'])
# def get_index():
#     return render_template('index.html')



# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
