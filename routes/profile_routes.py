from flask import Blueprint, request, jsonify
from models import update_profile, get_profile, swap_user_role
import jwt
from config import Config

profile_bp = Blueprint('profile', __name__)

def token_required(func):
    def wrapper(*args, **kwargs):
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        try:
            decoded = jwt.decode(token, Config.SECRET_KEY, algorithms=['HS256'])
            return func(decoded, *args, **kwargs)
        except:
            return jsonify({"error": "Unauthorized"}), 401
    wrapper.__name__ = func.__name__
    return wrapper

@profile_bp.route('/profile', methods=['POST'])
@token_required
def add_profile(decoded):
    data = request.json
    update_profile(decoded['user_id'], data['name'], data['age'], data['mobile'], data['email'], data['city'])
    return jsonify({"msg": "✅ Profile saved!"})

@profile_bp.route('/profile', methods=['GET'])
@token_required
def fetch_profile(decoded):
    profile = get_profile(decoded['user_id'])
    return jsonify({"profile": profile})

@profile_bp.route('/swap-role', methods=['POST'])
@token_required
def swap_role(decoded):
    if decoded['role'] != "super_admin":
        return jsonify({"error": "Only super_admin can swap roles"}), 403
    new_role = swap_user_role(decoded['user_id'])
    return jsonify({"msg": f"🔁 Role changed to {new_role}"})
