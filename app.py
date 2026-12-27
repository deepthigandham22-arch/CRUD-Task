from flask import Flask, request, redirect, render_template_string
import sqlite3

app = Flask(__name__)

# Database connection
def connect_db():
    return sqlite3.connect("jala.db")

# Create employee table
def create_table():
    con = connect_db()
    con.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            department TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()

# READ - Display employees
@app.route("/")
def home():
    con = connect_db()
    employees = con.execute(
        "SELECT * FROM employees"
    ).fetchall()
    con.close()

    return render_template_string("""
    <h1>JALA Magnus - Employee Management</h1>

    <h2>Add Employee</h2>
    <form action="/add" method="POST">
        <input name="name" placeholder="Employee Name" required>
        <input name="email" placeholder="Email" required>
        <input name="department" placeholder="Department" required>
        <button type="submit">Add Employee</button>
    </form>

    <h2>Employee Details</h2>

    {% for e in employees %}
        <p>
            {{e[0]}} - {{e[1]}} - {{e[2]}} - {{e[3]}}

            <a href="/edit/{{e[0]}}">Edit</a>

            <form action="/delete/{{e[0]}}" method="POST"
                  style="display:inline">
                <button>Delete</button>
            </form>
        </p>
    {% endfor %}
    """, employees=employees)


# CREATE - Add employee
@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    email = request.form["email"]
    department = request.form["department"]

    con = connect_db()
    con.execute(
        "INSERT INTO employees (name, email, department) VALUES (?, ?, ?)",
        (name, email, department)
    )
    con.commit()
    con.close()

    return redirect("/")


# UPDATE - Edit employee
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    con = connect_db()

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        department = request.form["department"]

        con.execute(
            "UPDATE employees SET name=?, email=?, department=? WHERE id=?",
            (name, email, department, id)
        )
        con.commit()
        con.close()
        return redirect("/")

    employee = con.execute(
        "SELECT * FROM employees WHERE id=?", (id,)
    ).fetchone()
    con.close()

    if employee is None:
        return "Employee not found", 404

    return render_template_string("""
    <h2>Edit Employee</h2>
    <form method="POST">
        <input name="name" value="{{employee[1]}}" required>
        <input name="email" value="{{employee[2]}}" required>
        <input name="department" value="{{employee[3]}}" required>
        <button>Update Employee</button>
    </form>
    """, employee=employee)


# DELETE - Remove employee
@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    con = connect_db()
    con.execute("DELETE FROM employees WHERE id=?", (id,))
    con.commit()
    con.close()

    return redirect("/")
@app.route("/more")
def more():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <body>
      <h2>Multiple Tabs</h2>
      <button onclick="showTab('plan')">Plan to Succeed</button>
      <button onclick="showTab('learn')">Unlearnings</button>
      <button onclick="showTab('ways')">Ways of Unlearning</button>

      <div id="plan" class="tab">Plan content here</div>
      <div id="learn" class="tab" style="display:none;">Unlearnings content here</div>
      <div id="ways" class="tab" style="display:none;">Ways of unlearning content here</div>

      <script>
        function showTab(id) {
          document.querySelectorAll('.tab').forEach(el => el.style.display = 'none');
          document.getElementById(id).style.display = 'block';
        }
      </script>
    </body>
    </html>
    """)
@app.route("/menu")
def menu():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Menu Feature</title>
    </head>
    <body>

        <h2>Menu Feature</h2>

        <nav>
            <a href="/">Home</a> |
            <a href="/more">Multiple Tabs</a> |
            <a href="/menu">Menu</a>
        </nav>

        <hr>

        <h3>Welcome to JALA Magnus</h3>
        <p>Select an option from the menu.</p>

    </body>
    </html>
    """)
@app.route("/autocomplete")
def autocomplete():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Autocomplete</title>
    </head>
    <body>
        <h2>Autocomplete Feature</h2>

        <label>Enter City Name:</label>
        <input type="text" id="city" list="cities"
               placeholder="Start typing a city">

        <datalist id="cities">
            <option value="Hyderabad">
            <option value="Bangalore">
            <option value="Chennai">
            <option value="Mumbai">
            <option value="Delhi">
            <option value="Nalgonda">
        </datalist>

    </body>
    </html>
    """)
@app.route("/collapsible")
def collapsible():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Collapsible Content</title>
    </head>
    <body>

        <h2>Collapsible Content</h2>

        <button onclick="toggleContent()">
            Click to Show / Hide
        </button>

        <div id="content" style="display:none;">
            <h3>Welcome to JALA Magnus</h3>
            <p>Collapsible content allows users
            to show or hide information.</p>
        </div>

        <script>
        function toggleContent() {
            var content = document.getElementById("content");

            if (content.style.display === "none") {
                content.style.display = "block";
            } else {
                content.style.display = "none";
            }
        }
        </script>

    </body>
    </html>
    """)
@app.route("/images")
def images():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Images Feature</title>
    </head>
    <body>

        <h2>Images Feature</h2>

        <h3>JALA Magnus Project</h3>

        <img src="https://placehold.co/300x200?text=JALA+Magnus"
             alt="JALA Magnus Sample Image"
             width="300">

        <p>This page displays an image using HTML.</p>

    </body>
    </html>
    """)
@app.route("/slider")
def slider():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Slider Feature</title>
    </head>
    <body>

        <h2>Slider Feature</h2>

        <label>Select a value:</label>

        <input type="range" id="mySlider"
               min="0" max="100" value="50"
               oninput="showValue()">

        <h3>Value: <span id="value">50</span></h3>

        <script>
        function showValue() {
            var slider = document.getElementById("mySlider");
            document.getElementById("value").innerHTML = slider.value;
        }
        </script>

    </body>
    </html>
    """)
@app.route("/tooltips")
def tooltips():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Tooltips Feature</title>
    </head>
    <body>

        <h2>Tooltips Feature</h2>

        <p title="This is a tooltip message">
            Move your mouse over this text.
        </p>

        <button title="Click this button to continue">
            Hover Over Me
        </button>

    </body>
    </html>
    """)
@app.route("/popups")
def popups():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Popups Feature</title>
    </head>
    <body>

        <h2>Popups Feature</h2>

        <button onclick="showPopup()">
            Click to Open Popup
        </button>

        <script>
        function showPopup() {
            alert("Welcome to JALA Magnus Project!");
        }
        </script>

    </body>
    </html>
    """)
@app.route("/links")
def links():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Links Feature</title>
    </head>
    <body>

        <h2>Links Feature</h2>

        <p>Useful Website Links:</p>

        <a href="https://www.google.com" target="_blank">
            Google
        </a>
        <br><br>

        <a href="https://www.python.org" target="_blank">
            Python
        </a>
        <br><br>

        <a href="https://flask.palletsprojects.com/" target="_blank">
            Flask Documentation
        </a>

    </body>
    </html>
    """)
@app.route("/css")
def css():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>CSS Properties</title>

        <style>
            body {
                background-color: lightblue;
                font-family: Arial;
                text-align: center;
            }

            h2 {
                color: darkblue;
                font-size: 30px;
            }

            p {
                color: darkgreen;
                font-size: 20px;
            }

            button {
                background-color: navy;
                color: white;
                padding: 12px;
                border: none;
                border-radius: 5px;
            }
        </style>
    </head>

    <body>

        <h2>CSS Properties Feature</h2>

        <p>Welcome to JALA Magnus Project!</p>

        <button>Click Me</button>

    </body>
    </html>
    """)
@app.route("/iframes")
def iframes():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>iFrame Feature</title>
    </head>
    <body>

        <h2>iFrame Feature</h2>

        <p>Displaying another webpage inside this page:</p>

        <iframe
            src="https://www.wikipedia.org/"
            width="600"
            height="400"
            title="Wikipedia">
        </iframe>

    </body>
    </html>
    """)
@app.route("/settings")
def settings():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Settings Feature</title>
    </head>
    <body id="page">

        <h2>Settings</h2>

        <label>Choose Background Colour:</label>

        <select onchange="changeColor(this.value)">
            <option value="white">White</option>
            <option value="lightblue">Light Blue</option>
            <option value="lightgreen">Light Green</option>
            <option value="lightyellow">Light Yellow</option>
        </select>

        <br><br>

        <label>Choose Text Size:</label>

        <select onchange="changeSize(this.value)">
            <option value="16px">Small</option>
            <option value="22px">Medium</option>
            <option value="28px">Large</option>
        </select>

        <br><br>

        <h3>Welcome to JALA Magnus</h3>

        <p id="message">
            You can customize your webpage using settings.
        </p>

        <button onclick="resetSettings()">
            Reset Settings
        </button>

        <script>
            function changeColor(color) {
                document.getElementById("page").style.backgroundColor = color;
            }

            function changeSize(size) {
                document.getElementById("message").style.fontSize = size;
            }

            function resetSettings() {
                document.getElementById("page").style.backgroundColor = "white";
                document.getElementById("message").style.fontSize = "16px";
            }
        </script>

    </body>
    </html>
    """)
if __name__ == "__main__":
    create_table()
    app.run(debug=True)
