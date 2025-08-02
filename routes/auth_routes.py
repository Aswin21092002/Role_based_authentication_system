from flask import Blueprint, request, render_template, jsonify, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import jwt, datetime
from functools import wraps
from config import Config
from models import get_user_by_username, insert_user, update_profile

auth_bp = Blueprint('auth', __name__)

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.cookies.get('token')
        if not token:
            return redirect(url_for('auth.login'))
        try:
            data = jwt.decode(token, Config.SECRET_KEY, algorithms=['HS256'])
        except:
            return redirect(url_for('auth.login'))
        return f(data, *args, **kwargs)
    return decorated

@auth_bp.route('/')
def home():
    return render_template('home.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.form
        if data.get('password') != data.get('confirm_password'):
            return render_template('register.html', error="Passwords do not match")
        if get_user_by_username(data['username']):
            return render_template('register.html', error="Username already taken")
        hashed_pw = generate_password_hash(data['password'])
        insert_user(data['username'], hashed_pw, data['role'])
        # Redirect to login after registration
        return redirect(url_for('auth.login'))
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.form
        user = get_user_by_username(data['username'])
        if user and check_password_hash(user[2], data['password']):
            payload = {
                'user_id': user[0],
                'username': user[1],
                'role': user[3],
                'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=2)
            }
            token = jwt.encode(payload, Config.SECRET_KEY, algorithm='HS256')
            resp = redirect(url_for('auth.user_options'))
            resp.set_cookie('token', token, httponly=True)
            return resp
        return render_template('login.html', error="Invalid credentials")
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    resp = redirect(url_for('auth.login'))
    resp.delete_cookie('token')
    return resp

@auth_bp.route('/user-options')
@token_required
def user_options(current_user):
    return render_template('user_options.html', username=current_user['username'])

@auth_bp.route('/enter-records', methods=['GET', 'POST'])
@token_required
def enter_records(current_user):
    username = current_user['username']
    if request.method == 'POST':
        data = request.form
        update_profile(
            username,
            data.get('name'),
            data.get('age'),
            data.get('mobile'),
            data.get('email'),
            data.get('city')
        )
        return render_template('enter_records.html', success="Profile info saved!", username=username)
    else:
        user = get_user_by_username(username)
        user_data = {
            "name": user[4] or "",
            "age": user[5] or "",
            "mobile": user[6] or "",
            "email": user[7] or "",
            "city": user[8] or ""
        }
        return render_template('enter_records.html', user=user_data, username=username)

@auth_bp.route('/dashboard')
@token_required
def dashboard(current_user):
    user = get_user_by_username(current_user['username'])
    if not user:
        return "User not found", 404
    user_data = {
        "name": user[4] or "-",
        "age": user[5] or "-",
        "mobile": user[6] or "-",
        "email": user[7] or "-",
        "city": user[8] or "-"
    }
    return render_template('dashboard.html', user=user_data, username=current_user['username'])
