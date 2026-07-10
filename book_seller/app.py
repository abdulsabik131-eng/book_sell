from flask import Flask, render_template, request, redirect
from db import cursor, db

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/save", methods=["POST"])
def save():

    name = request.form["name"]
    email = request.form["email"]
    password = request.form["password"]

    sql = "INSERT INTO users(name,email,password) VALUES(%s,%s,%s)"
    val = (name,email,password)

    cursor.execute(sql,val)
    db.commit()

    return redirect("/")


@app.route("/login", methods=["POST"])
def login():

    email = request.form["email"]
    password = request.form["password"]

    sql = "SELECT * FROM users WHERE email=%s AND password=%s"

    cursor.execute(sql,(email,password))

    user = cursor.fetchone()

    if user:
        return redirect("/home")
    else:
        return "Login Failed"


@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/buy/<int:id>")

def buy_page(id):

    cursor.execute("SELECT * FROM books WHERE id=%s",(id,))
    book = cursor.fetchone()

    return render_template("buy_book.html", book=book)

@app.route("/sell")
def sell():
    return render_template("sell.html")


@app.route("/addbook", methods=["POST"])
def addbook():

    book = request.form["book"]
    dept = request.form["dept"]
    price = request.form["price"]
    seller = request.form["seller"]

    sql = "INSERT INTO books(book_name,department,price,seller) VALUES(%s,%s,%s,%s)"

    cursor.execute(sql,(book,dept,price,seller))
    db.commit()

    return redirect("/books")


@app.route("/books")
def books():

    cursor.execute("SELECT * FROM books")

    data = cursor.fetchall()

    return render_template("books.html", books=data)


if __name__ == "__main__":
    app.run(debug=True)