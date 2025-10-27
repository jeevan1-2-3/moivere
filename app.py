from flask import Flask, render_template, request, redirect, url_for, session, flash # type: ignore
import sqlite3

app = Flask(__name__)
app.secret_key = 'secretkey123'  # Needed for sessions

# Create database
def init_db():
    conn = sqlite3.connect('movies.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE,
                    password TEXTecho "# moivere" >> README.md
                    
                )''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    if 'username' in session:
        movies = [
            {"title": "Inception", "year": "2010", "poster": "https://m.media-amazon.com/images/I/51kKpNITFBL._AC_.jpg"},
            {"title": "Interstellar", "year": "2014", "poster": "https://m.media-amazon.com/images/I/91kFYg4fX3L._AC_SL1500_.jpg"},
            {"title": "The Dark Knight", "year": "2008", "poster": "https://m.media-amazon.com/images/I/71poxbYTbPL._AC_SL1188_.jpg"},
        ]
        return render_template('home.html', username=session['username'], movies=movies)
    else:
        return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = sqlite3.connect('movies.db')
        c = conn.cursor()
        try:
            c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
            flash("Registration successful! Please login.", "success")
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash("Username already exists!", "danger")
        finally:
            conn.close()
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('movies.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = c.fetchone()
        conn.close()

        if user:
            session['username'] = username
            return redirect(url_for('index'))
        else:
            flash("Invalid username or password", "danger")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    flash("You have been logged out.", "info")
    return redirect(url_for('login'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
