import os
from flask import Flask, request, render_template
from lib.database_connection import get_flask_database_connection
from lib.database_connection import DatabaseConnection
from lib.user_repository import UserRepository
from werkzeug.security import generate_password_hash

# Create a new Flask app
app = Flask(__name__)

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

    return redirect("/home")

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
