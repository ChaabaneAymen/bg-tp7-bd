# Import Flask tools (Course slides 93-105)
from flask import Flask, render_template, request, redirect

# Import MySQL connector (Course slides 93-102)
from flaskext.mysql import MySQL


# Create Flask application (TP slide 32)
app = Flask(__name__)

# Create MySQL connector (Course slide 99)
mysql = MySQL()

# Configure database connection (TP slide 33, Course slides 100-102)
app.config["MYSQL_DATABASE_HOST"] = "localhost"
app.config["MYSQL_DATABASE_PORT"] = 3306
app.config["MYSQL_DATABASE_USER"] = "root"
app.config["MYSQL_DATABASE_PASSWORD"] = "pass_root"
app.config["MYSQL_DATABASE_DB"] = "db_persons"

# Connect MySQL to Flask (Course slide 100)
mysql.init_app(app)


# Display insertion form (TP slide 32)
# Route declaration (Flask)
@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")


# Insert a person (TP slides 33-34)
# Route declaration and POST method
# Form data retrieval (Course slide 86)
# SQL INSERT (TP slide 25)
@app.route("/addPerson", methods=["POST"])
def addPerson():

    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    # Connect to database (Course slides 103-105)
    conn = mysql.connect()
    cursor = conn.cursor()

    # Get the last ID
    cursor.execute("SELECT MAX(ID) FROM Person")
    result = cursor.fetchone()

    # Calculate new ID
    if result[0] is None:
        new_id = 1
    else:
        new_id = result[0] + 1

    # Insert new person (TP slide 25)
    cursor.execute(
        "INSERT INTO Person VALUES (%s, %s, %s, %s)",
        (new_id, nom, prenom, points)
    )

    # Save changes
    conn.commit()

    # Close connection
    cursor.close()
    conn.close()

    return redirect("/")


# Display update form (TP slide 36)
# Route declaration (Flask)
@app.route("/formUpdate")
def formUpdate():
    return render_template("formUpdate.html")


# Update a person (TP slides 37-38)
# Route declaration and POST method
# Form data retrieval (Course slide 86)
# SQL UPDATE (TP slide 25)
@app.route("/updatePerson", methods=["POST"])
def updatePerson():

    id = request.form["valId"]
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    # Connect to database
    conn = mysql.connect()
    cursor = conn.cursor()

    # Update person information
    cursor.execute(
        "UPDATE Person SET NOM=%s, PRENOM=%s, POINTS=%s WHERE ID=%s",
        (nom, prenom, points, id)
    )

    # Save changes
    conn.commit()

    # Close connection
    cursor.close()
    conn.close()

    return redirect("/")


# Display deletion form (TP slide 40)
# Route declaration (Flask)
@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")


# Delete a person (TP slides 41-42)
# Route declaration and POST method
# Form data retrieval (Course slide 86)
# SQL DELETE (TP slide 25)
@app.route("/deletePerson", methods=["POST"])
def deletePerson():

    id = request.form["valId"]

    # Connect to database
    conn = mysql.connect()
    cursor = conn.cursor()

    # Delete person
    cursor.execute("DELETE FROM Person WHERE ID=%s", (id,))

    # Save changes
    conn.commit()

    # Close connection
    cursor.close()
    conn.close()

    return redirect("/")


# Display all persons (TP slides 44-46)
# Route declaration (Flask)
# SQL SELECT (TP slide 25)
# Template rendering (Course slides 103-105)
@app.route("/")
def index():

    # Connect to database
    conn = mysql.connect()
    cursor = conn.cursor()

    # Select all persons
    cursor.execute("SELECT * FROM Person")

    # Get all rows
    data = cursor.fetchall()

    # Close connection
    cursor.close()
    conn.close()

    # Display data in index.html
    return render_template("index.html", data=data)

# exo15
# @app.route('/')
# def index():
#     conn = mysql.connect()
#     cursor = conn.cursor()
#
#     cursor.execute("SELECT * FROM Person")
#     data = cursor.fetchall()
#
#     cursor.close()
#
#     return render_template('index.html', data=data)

# Display persons as JSON (TP slide 49)
# SQL SELECT (TP slide 25)
# JSON response (Flask)
@app.route("/dateJson")
def dateJson():

    # Connect to database
    conn = mysql.connect()
    cursor = conn.cursor()

    # Select all persons
    cursor.execute("SELECT * FROM Person")

    # Get all rows
    rows = cursor.fetchall()

    # Close connection
    cursor.close()
    conn.close()

    # Convert rows into dictionaries
    data = [
        {
            "id": row[0],
            "nom": row[1],
            "prenom": row[2],
            "points": row[3]
        }
        for row in rows
    ]

    return render_template("dataJson.html", data=data)


# Main program (Python main entry point)
if __name__ == "__main__":
    app.run(port=5000, debug=True, use_reloader=False)