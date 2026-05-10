from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Home page → Dashboard
@app.route('/')
def home():
    return redirect('/dashboard')


# Add donor
@app.route('/add', methods=['GET','POST'])
def add_donor():
    message = ""

    if request.method == 'POST':
        name = request.form['name']
        blood = request.form['blood']
        phone = request.form['phone']
        alt_phone = request.form['alt_phone']
        email = request.form['email']
        address = request.form['address']
        gender = request.form['gender']

        # ✅ Phone validation
        if len(phone) != 10 or not phone.isdigit():
            message = "❌ Phone number must be exactly 10 digits!"
            return render_template('add_donor.html', message=message)

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()

        # ✅ Duplicate check
        cur.execute("SELECT * FROM donors WHERE phone=? OR email=?", (phone, email))
        existing = cur.fetchone()

        if existing:
            conn.close()
            message = "❌ Donor already exists!"
            return render_template('add_donor.html', message=message)

        # ✅ Insert data
        cur.execute("""
            INSERT INTO donors (name, blood, phone, alt_phone, email, address, gender)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, blood, phone, alt_phone, email, address, gender))

        conn.commit()
        conn.close()

        # ✅ Success message (stay on same page)
        message = "✅ Donor details stored successfully!"
        return render_template('add_donor.html', message=message)

    return render_template('add_donor.html', message=message)


# View donors
@app.route('/donors')
def donors():
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM donors")
    data = cur.fetchall()
    conn.close()
    return render_template('donor_list.html', donors=data)


# Search donors
@app.route('/search', methods=['GET','POST'])
def search():
    message = ""
    donors = []

    if request.method == 'POST':
        blood = request.form['blood']
        conn = sqlite3.connect('database.db')
        cur = conn.cursor()
        cur.execute("SELECT * FROM donors WHERE blood=?", (blood,))
        donors = cur.fetchall()
        conn.close()

        if donors:
            message = f"Blood group {blood} is available! ✅"
        else:
            message = f"Blood group {blood} is not available. ❌"

    return render_template('search.html', message=message, donors=donors)


# Dashboard
@app.route('/dashboard')
def dashboard():
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM donors")
    total_donors = cur.fetchone()[0]

    cur.execute("SELECT blood, COUNT(*) FROM donors GROUP BY blood")
    blood_counts = cur.fetchall()

    conn.close()
    return render_template('dashboard.html', total_donors=total_donors, blood_counts=blood_counts)


# Delete donor
@app.route('/delete/<int:id>')
def delete_donor(id):
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("DELETE FROM donors WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/donors')


if __name__ == '__main__':
    app.run(debug=True)