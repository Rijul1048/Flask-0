from flask import Flask, render_template, request


app = Flask(__name__)

@app.route("/")
def home():
    title = "My First Page"
    author = "Akash Sharma"
    return render_template('home.html', x=title, y=author, z='27 June 2026' )


@app.route("/about")
def about():
    return render_template('about.html' )


@app.route("/six")
def six():
    return render_template('six.html' )

@app.route("/students")
def students():
    std1 = {
        '1': 'akash',
        '2': 'suraj',
        '3': 'neha',
        '4': 'sneha',
    }
    return render_template('students.html', std=std1)

@app.route("/view_student", methods=["GET"])
def view_student():
    id = request.args.get("id", default=1)
    name = request.args.get("name", default="guest")
    return str(f"{id} {name}")

    

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
    else:
        username = request.args.get("username")
        password = request.args.get("password")
        
    if username and password:
        return f"Welcome {username}"
    
    return render_template("login.html")

app.run(debug=True)