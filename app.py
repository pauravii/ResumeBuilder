
Pauravi Desai
1:32 PM (0 minutes ago)
to me


import os
import bcrypt

from dotenv import load_dotenv
from flask import (
Flask,
render_template,
request,
redirect,
url_for,
session
)
import mysql.connector


# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
raise RuntimeError(
"FLASK_SECRET_KEY is missing. Configure your .env file."
)

app.config.update(
SESSION_COOKIE_HTTPONLY=True,
SESSION_COOKIE_SAMESITE="Lax"
)


# ==========================================
# DATABASE CONNECTION
# ==========================================

mydb = mysql.connector.connect(
host=os.getenv("DB_HOST", "localhost"),
user=os.getenv("DB_USER"),
password=os.getenv("DB_PASSWORD"),
database=os.getenv("DB_NAME", "resumego_db")
)


# ==========================================
# PASSWORD SECURITY
# ==========================================

def hash_password(password):
return bcrypt.hashpw(
password.encode("utf-8"),
bcrypt.gensalt()
).decode("utf-8")


def verify_password(password, stored_password):
# Verify previously hashed passwords
if stored_password.startswith(("$2a$", "$2b$", "$2y$")):
return bcrypt.checkpw(
password.encode("utf-8"),
stored_password.encode("utf-8")
)

# Temporary compatibility with existing plain-text accounts
return password == stored_password


# ==========================================
# SIGNUP
# ==========================================

@app.route('/signup', methods=['GET', 'POST'])
def signup():

if request.method == 'POST':

fullname = request.form.get('fullname')
email = request.form.get('email')
contact = request.form.get('contact')
password = request.form.get('password')
confirm_password = request.form.get('confirm_password')

if not all([fullname, email, password, confirm_password]):
return "Please fill in all required fields."

if password != confirm_password:
return "Passwords do not match!"

cursor = mydb.cursor()

try:
cursor.execute(
"SELECT id FROM users WHERE email = %s",
(email,)
)

existing_user = cursor.fetchone()

if existing_user:
return "Email already registered!"

secured_password = hash_password(password)

cursor.execute(
"""
INSERT INTO users
(fullname, email, contact, password)
VALUES (%s, %s, %s, %s)
""",
(fullname, email, contact, secured_password)
)

mydb.commit()

finally:
cursor.close()

return redirect(url_for('login'))

return render_template('signup.html')


# ==========================================
# LOGIN
# ==========================================

@app.route('/login', methods=['GET', 'POST'])
def login():

if request.method == 'POST':

email = request.form.get('email')
password = request.form.get('password')

if not email or not password:
return "Please enter email and password."

cursor = mydb.cursor()

try:
cursor.execute(
"""
SELECT id, password
FROM users
WHERE email = %s
""",
(email,)
)

user = cursor.fetchone()

if not user:
return "Invalid credentials! Please try again."

user_id = user[0]
stored_password = user[1]

if not verify_password(password, stored_password):
return "Invalid credentials! Please try again."

# Upgrade old plain-text passwords after successful login
if not stored_password.startswith(("$2a$", "$2b$", "$2y$")):

secured_password = hash_password(password)

cursor.execute(
"""
UPDATE users
SET password = %s
WHERE id = %s
""",
(secured_password, user_id)
)

mydb.commit()

session.clear()
session['user_id'] = user_id

return redirect(url_for('info'))

finally:
cursor.close()

return render_template('login.html')


# ==========================================
# RESUME INFORMATION
# ==========================================

@app.route('/info')
def info():

if 'user_id' not in session:
return redirect(url_for('login'))

return render_template('info.html')


# ==========================================
# RESUME TEMPLATE SELECTION
# ==========================================

@app.route('/templates')
def templates():

if 'user_id' not in session:
return redirect(url_for('login'))

return render_template('templates.html')


# ==========================================
# DISPLAY SELECTED TEMPLATE
# ==========================================

@app.route('/template<int:template_id>')
def show_template(template_id):

if 'user_id' not in session:
return redirect(url_for('login'))

valid_templates = [1, 2, 3, 4]

if template_id not in valid_templates:
return "Template not found", 404

return render_template(f'template{template_id}.html')


# ==========================================
# LOGOUT
# ==========================================

@app.route('/logout')
def logout():

session.clear()

return redirect(url_for('login'))


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":
app.run(debug=False)
