from flask import Flask, request, jsonify , render_template
from flask_cors import CORS
from database import get_db
import bcrypt
import requests
from mail import send_email
from dotenv import load_dotenv

load_dotenv()


app = Flask(__name__)
CORS(app)

# ---------------------------
# CREATE TABLES
# ---------------------------
def init_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            phone TEXT,
            email TEXT,
            address TEXT,
            instrument TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admin (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            password TEXT
        )
    """)

    conn.close()


# ---------------------------
# REGISTER STUDENT
# ---------------------------
@app.route("/join.html", methods=["POST"])
def register():
    form_data = dict(request.form)
    Name = request.form['name']
    Phone = request.form['phone']
    Email = request.form['email']
    Address = request.form['address']
    Ins = request.form['instrument']

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO registrations (name, phone, email, address, instrument)
        VALUES (?, ?, ?, ?, ?)
    """, (
        Name,Phone,Email,Address,Ins
    ))

    conn.commit()
    conn.close()

    try:
        send_email(Name,Phone,Email,Address,Ins)
    except Exception as e:
        return f"error: {e} mail not sent data saved in database"

    return render_template("success.html")

    



    
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/join')
def join():
    return render_template('join.html')

@app.route('/index')
def index1():
    return index()

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/success')
def success():
    return render_template('success.html')

@app.route('/kids')
def kids():
    return render_template('kids.html')

@app.route("/parent")
def parent():
    return render_template("parent.html")


@app.route("/piano")
def piano():
    return render_template("piano.html")

@app.route("/pads")
def pads():
    return render_template("pads.html")


@app.route("/terms")
def terms():
    return render_template("terms.html")

@app.route("/fb")
def fb():
    return render_template("fb.html")

@app.route("/dis")
def dis():
    return render_template("dis.html")

@app.route('/pp')
def pp():
    return render_template('pp.html')

# ---------------------------
# VIEW ALL REGISTRATIONS (ADMIN)
# ---------------------------
@app.route("/registrations", methods=["GET"])
def view_registrations():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM registrations ORDER BY created_at DESC")
    rows = cursor.fetchall()

    data = [dict(row) for row in rows]
    conn.close()

    return jsonify(data)

@app.route("/admin.html")
def admin():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM registrations")
    data = cursor.fetchall()
    conn.close()    

    return render_template("admin.html", data=data)

@app.route("/clear",methods = ['POST'])
def clear():
    conn = get_db()
    curser = conn.cursor()
    curser.execute('DELETE FROM registrations')
    conn.commit()
    conn.close()

    return "all are cleared"
# ---------------------------
# RUN SERVER
# ---------------------------
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
