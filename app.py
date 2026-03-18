import os
from flask import Flask, request, render_template, redirect, session
from lib.database_connection import get_flask_database_connection
from lib.database_connection import DatabaseConnection
from lib.user_repository import UserRepository
from werkzeug.security import generate_password_hash, check_password_hash
from lib.listing_repository import ListingRepository

# Create a new Flask app
app = Flask(__name__)
app.secret_key = "VolcanoSecret"
# connection = DatabaseConnection
# connection.connect(app)
# user_repo = UserRepository(connection)


# == Your Routes Here ==

@app.route("/signup", methods=["GET"])
def get_signup():
    return render_template("signup.html")

@app.route("/signup", methods=["POST"])
def post_signup():
    connection = get_flask_database_connection(app)
    user_repo = UserRepository(connection)
    first_name = request.form["first_name"]
    last_name = request.form["last_name"]
    email = request.form["email"]
    password = request.form["password"]

    password_hash = generate_password_hash(password)

    user_repo.create(first_name, last_name, email, password_hash)

    return redirect("/login")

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
    return render_template("listings/home.html", listings=listings)


@app.route("/listings/<int:id>")
def get_single_listing(id):
    connection = get_flask_database_connection(app)
    repository = ListingRepository(connection)
    listing = repository.find(id)
    return render_template("listings/show.html", listing=listing)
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
