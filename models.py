from flask_mysqldb import MySQL

mysql = MySQL()

def get_user_by_username(username):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users WHERE username = %s", (username,))
    return cur.fetchone()

def insert_user(username, password, role):
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO users (username, password, role) VALUES (%s, %s, %s)", (username, password, role))
    mysql.connection.commit()

def update_profile(username, name, age, mobile, email, city):
    cur = mysql.connection.cursor()
    cur.execute("""
        UPDATE users 
        SET name=%s, age=%s, mobile=%s, email=%s, city=%s 
        WHERE username=%s
    """, (name, age, mobile, email, city, username))
    mysql.connection.commit()
    cur.close()

def get_profile(user_id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT name, age, mobile, email, city FROM users WHERE id=%s", (user_id,))
    return cur.fetchone()

def swap_user_role(user_id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT role FROM users WHERE id=%s", (user_id,))
    current_role = cur.fetchone()[0]
    new_role = "super_admin" if current_role == "admin" else "admin"
    cur.execute("UPDATE users SET role=%s WHERE id=%s", (new_role, user_id))
    mysql.connection.commit()
    return new_role
