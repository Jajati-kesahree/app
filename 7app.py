import streamlit as st
import sqlite3
import pandas as pd

# ------------------- Database Setup -------------------
conn = sqlite3.connect('users.db')
c = conn.cursor()

# Create tables if not exist
c.execute('''CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)''')

c.execute('''CREATE TABLE IF NOT EXISTS details (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    name TEXT,
    father_name TEXT,
    address TEXT,
    student_class TEXT
)''')
conn.commit()


# ------------------- Helper Functions -------------------
def create_user(username, password, role="user"):
    try:
        c.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", (username, password, role))
        conn.commit()
        return True
    except:
        return False

def check_user(username, password):
    c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    return c.fetchone()

def get_role(username):
    c.execute("SELECT role FROM users WHERE username=?", (username,))
    role = c.fetchone()
    return role[0] if role else None

def save_details(username, name, father_name, address, student_class):
    # Check if user already has details
    c.execute("SELECT * FROM details WHERE username=?", (username,))
    if c.fetchone():
        c.execute("UPDATE details SET name=?, father_name=?, address=?, student_class=? WHERE username=?",
                  (name, father_name, address, student_class, username))
    else:
        c.execute("INSERT INTO details (username, name, father_name, address, student_class) VALUES (?, ?, ?, ?, ?)",
                  (username, name, father_name, address, student_class))
    conn.commit()

def get_user_details(username):
    c.execute("SELECT name, father_name, address, student_class FROM details WHERE username=?", (username,))
    return c.fetchone()

def get_all_details():
    return pd.read_sql("SELECT * FROM details", conn)


# ------------------- Pages -------------------
def signup_page():
    st.title("🆕 Create New Account")
    new_user = st.text_input("Username")
    new_pass = st.text_input("Password", type="password")
    role = st.selectbox("Select Role", ["user", "admin"])  # ✅ Added role choice

    if st.button("Sign Up"):
        if create_user(new_user, new_pass, role):
            st.success(f"✅ Account created as {role}! Please login.")
        else:
            st.error("⚠ Username already exists.")


def login_page():
    st.title("🔐 Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = check_user(username, password)
        if user:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.session_state.role = get_role(username)
            st.success("✅ Login Successful!")
            st.rerun()
        else:
            st.error("❌ Invalid credentials")


def logout():
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.role = ""
    st.success("✅ Logged out successfully")
    st.rerun()


def user_dashboard():
    st.title("👤 User Dashboard")
    st.write(f"Welcome, **{st.session_state.username}**")

    # Fetch existing details if any
    details = get_user_details(st.session_state.username)

    name = st.text_input("Enter Your Name:", value=details[0] if details else "")
    fname = st.text_input("Enter Your Father's Name:", value=details[1] if details else "")
    adr = st.text_area("Enter Your Address:", value=details[2] if details else "")
    student_class = st.selectbox("Select Your Class:",
                                  (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, "B.Tech", "M.Tech", "B.Com"),
                                  index=(0 if not details else 0))

    if st.button("Save Details"):
        save_details(st.session_state.username, name, fname, adr, student_class)
        st.success("✅ Details saved successfully!")

    if st.button("Logout"):
        logout()


def admin_dashboard():
    st.title("📊 Admin Dashboard")
    st.write("Here are all user submissions (Read-Only):")
    df = get_all_details()
    st.dataframe(df)  # ✅ Only view, no edit

    if st.button("Logout"):
        logout()


# ------------------- Main App -------------------
st.set_page_config(page_title="User Management System", layout="centered")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.role = ""

menu = ["Login", "Sign Up"]
if not st.session_state.logged_in:
    choice = st.sidebar.selectbox("Menu", menu)
    if choice == "Login":
        login_page()
    else:
        signup_page()
else:
    if st.session_state.role == "admin":
        admin_dashboard()  # ✅ Admin only sees data
    else:
        user_dashboard()  # ✅ User can edit only their own details
