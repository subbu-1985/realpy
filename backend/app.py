# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from flask_pymongo import PyMongo
# from bson import ObjectId
# from datetime import datetime
# import os

# app = Flask(__name__)
# CORS(app)

# # MongoDB Configuration
# app.config["MONGO_URI"] = os.environ.get("MONGO_URI", "mongodb://localhost:27017/realtrust")
# mongo = PyMongo(app)

# # Helper function to serialize MongoDB documents
# def serialize_doc(doc):
#     if doc:
#         doc['_id'] = str(doc['_id'])
#         return doc
#     return None

# # ========== HOME ROUTE ==========
# @app.route('/')
# def home():
#     return jsonify({
#         'message': 'Real Trust API is running!',
#         'version': '1.0.0',
#         'endpoints': {
#             'projects': '/api/projects',
#             'clients': '/api/clients',
#             'contacts': '/api/contacts',
#             'subscribers': '/api/subscribers'
#         }
#     })

# # ========== PROJECTS ROUTES ==========

# @app.route('/api/projects', methods=['GET'])
# def get_projects():
#     try:
#         projects = list(mongo.db.projects.find().sort('createdAt', -1))
#         return jsonify([serialize_doc(p) for p in projects])
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/projects', methods=['POST'])
# def create_project():
#     try:
#         data = request.get_json()
        
#         if not all(key in data for key in ['name', 'description', 'image']):
#             return jsonify({'error': 'All fields are required'}), 400
        
#         project = {
#             'name': data['name'],
#             'description': data['description'],
#             'image': data['image'],
#             'createdAt': datetime.utcnow()
#         }
        
#         result = mongo.db.projects.insert_one(project)
#         project['_id'] = str(result.inserted_id)
        
#         return jsonify({'message': 'Project created successfully', 'project': project}), 201
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/projects/<id>', methods=['DELETE'])
# def delete_project(id):
#     try:
#         result = mongo.db.projects.delete_one({'_id': ObjectId(id)})
        
#         if result.deleted_count == 0:
#             return jsonify({'error': 'Project not found'}), 404
        
#         return jsonify({'message': 'Project deleted successfully'})
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# # ========== CLIENTS ROUTES ==========

# @app.route('/api/clients', methods=['GET'])
# def get_clients():
#     try:
#         clients = list(mongo.db.clients.find().sort('createdAt', -1))
#         return jsonify([serialize_doc(c) for c in clients])
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/clients', methods=['POST'])
# def create_client():
#     try:
#         data = request.get_json()
        
#         required_fields = ['name', 'designation', 'description', 'image']
#         if not all(key in data for key in required_fields):
#             return jsonify({'error': 'All fields are required'}), 400
        
#         client = {
#             'name': data['name'],
#             'designation': data['designation'],
#             'description': data['description'],
#             'image': data['image'],
#             'createdAt': datetime.utcnow()
#         }
        
#         result = mongo.db.clients.insert_one(client)
#         client['_id'] = str(result.inserted_id)
        
#         return jsonify({'message': 'Client created successfully', 'client': client}), 201
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/clients/<id>', methods=['DELETE'])
# def delete_client(id):
#     try:
#         result = mongo.db.clients.delete_one({'_id': ObjectId(id)})
        
#         if result.deleted_count == 0:
#             return jsonify({'error': 'Client not found'}), 404
        
#         return jsonify({'message': 'Client deleted successfully'})
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# # ========== CONTACTS ROUTES ==========

# @app.route('/api/contacts', methods=['GET'])
# def get_contacts():
#     try:
#         contacts = list(mongo.db.contacts.find().sort('submittedAt', -1))
#         return jsonify([serialize_doc(c) for c in contacts])
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/contacts', methods=['POST'])
# def create_contact():
#     try:
#         data = request.get_json()
        
#         required_fields = ['fullName', 'email', 'mobile', 'city']
#         if not all(key in data for key in required_fields):
#             return jsonify({'error': 'All fields are required'}), 400
        
#         contact = {
#             'fullName': data['fullName'],
#             'email': data['email'],
#             'mobile': data['mobile'],
#             'city': data['city'],
#             'submittedAt': datetime.utcnow()
#         }
        
#         result = mongo.db.contacts.insert_one(contact)
#         contact['_id'] = str(result.inserted_id)
        
#         return jsonify({'message': 'Contact submitted successfully', 'contact': contact}), 201
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/contacts/<id>', methods=['DELETE'])
# def delete_contact(id):
#     try:
#         result = mongo.db.contacts.delete_one({'_id': ObjectId(id)})
        
#         if result.deleted_count == 0:
#             return jsonify({'error': 'Contact not found'}), 404
        
#         return jsonify({'message': 'Contact deleted successfully'})
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# # ========== SUBSCRIBERS ROUTES ==========

# @app.route('/api/subscribers', methods=['GET'])
# def get_subscribers():
#     try:
#         subscribers = list(mongo.db.subscribers.find().sort('subscribedAt', -1))
#         return jsonify([serialize_doc(s) for s in subscribers])
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/subscribers', methods=['POST'])
# def create_subscriber():
#     try:
#         data = request.get_json()
        
#         if 'email' not in data:
#             return jsonify({'error': 'Email is required'}), 400
        
#         # Check if email already exists
#         existing = mongo.db.subscribers.find_one({'email': data['email']})
#         if existing:
#             return jsonify({'error': 'Email already subscribed'}), 409
        
#         subscriber = {
#             'email': data['email'],
#             'subscribedAt': datetime.utcnow()
#         }
        
#         result = mongo.db.subscribers.insert_one(subscriber)
#         subscriber['_id'] = str(result.inserted_id)
        
#         return jsonify({'message': 'Subscribed successfully', 'subscriber': subscriber}), 201
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/api/subscribers/<id>', methods=['DELETE'])
# def delete_subscriber(id):
#     try:
#         result = mongo.db.subscribers.delete_one({'_id': ObjectId(id)})
        
#         if result.deleted_count == 0:
#             return jsonify({'error': 'Subscriber not found'}), 404
        
#         return jsonify({'message': 'Subscriber deleted successfully'})
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# # ========== STATS ROUTE ==========

# @app.route('/api/stats', methods=['GET'])
# def get_stats():
#     try:
#         stats = {
#             'projects': mongo.db.projects.count_documents({}),
#             'clients': mongo.db.clients.count_documents({}),
#             'contacts': mongo.db.contacts.count_documents({}),
#             'subscribers': mongo.db.subscribers.count_documents({})
#         }
#         return jsonify(stats)
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# # Error handlers
# @app.errorhandler(404)
# def not_found(e):
#     return jsonify({'error': 'Route not found'}), 404

# @app.errorhandler(500)
# def server_error(e):
#     return jsonify({'error': 'Internal server error'}), 500

# if __name__ == '__main__':
#     app.run(debug=True, host='0.0.0.0', port=5000)










































from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import json
from datetime import datetime
import uuid

# Get absolute path of project root
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

app = Flask(
    __name__,
    template_folder=FRONTEND_DIR,
    static_folder=FRONTEND_DIR,
    static_url_path=''
)

CORS(app)

# Serve static files with proper MIME types
@app.route('/css/<path:filename>')
def serve_css(filename):
    return send_from_directory(os.path.join(FRONTEND_DIR, 'css'), filename, mimetype='text/css')

@app.route('/js/<path:filename>')
def serve_js(filename):
    return send_from_directory(os.path.join(FRONTEND_DIR, 'js'), filename, mimetype='application/javascript')

@app.route('/assets/<path:filename>')
def serve_assets(filename):
    return send_from_directory(os.path.join(FRONTEND_DIR, 'assets'), filename)

# Path to credentials JSON file
CREDENTIALS_FILE = os.path.join(os.path.dirname(__file__), "credentials.json")

# ========== HELPER FUNCTIONS ==========

def load_credentials():
    """Load credentials from JSON file"""
    try:
        with open(CREDENTIALS_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"admins": [], "users": []}

def save_credentials(data):
    """Save credentials to JSON file"""
    try:
        with open(CREDENTIALS_FILE, 'w') as f:
            json.dump(data, f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving credentials: {e}")
        return False

def find_user(email, user_type):
    """Find user by email in the specified user type"""
    credentials = load_credentials()
    users_list = credentials.get(f"{user_type}s", [])
    
    for user in users_list:
        if user['email'].lower() == email.lower():
            return user
    return None

# ========== AUTH ROUTES ==========

@app.route("/login", methods=["GET"])
def login_page():
    """Serve login page"""
    return render_template("login.html")

@app.route("/api/signin", methods=["POST"])
def signin():
    """Handle sign in request"""
    try:
        data = request.get_json()
        
        # Validate input
        if not data or not all(key in data for key in ['email', 'password', 'userType']):
            return jsonify({'message': 'Missing email, password, or user type'}), 400
        
        email = data.get('email', '').strip().lower()
        password = data.get('password', '').strip()
        user_type = data.get('userType', '').lower()
        
        # Validate user type
        if user_type not in ['user', 'admin']:
            return jsonify({'message': 'Invalid user type'}), 400
        
        # Find user
        user = find_user(email, user_type)
        
        # Check credentials
        if not user:
            return jsonify({'message': 'Invalid email or password'}), 401
        
        if user['password'] != password:
            return jsonify({'message': 'Invalid email or password'}), 401
        
        # Generate token (simple implementation - in production use JWT)
        token = str(uuid.uuid4())
        
        # Return success response
        return jsonify({
            'message': f'Welcome {user.get("name", email)}!',
            'token': token,
            'id': user.get('id'),
            'name': user.get('name'),
            'email': user['email'],
            'role': user_type
        }), 200
        
    except Exception as e:
        print(f"Sign in error: {e}")
        return jsonify({'message': 'Server error during sign in'}), 500

@app.route("/api/signup", methods=["POST"])
def signup():
    """Handle user sign up"""
    try:
        data = request.get_json()
        
        # Validate input
        if not all(key in data for key in ['email', 'password', 'fullname', 'userType']):
            return jsonify({'message': 'All fields are required'}), 400
        
        email = data.get('email', '').strip().lower()
        password = data.get('password', '').strip()
        fullname = data.get('fullname', '').strip()
        user_type = data.get('userType', '').lower()
        
        # Validate user type
        if user_type not in ['user', 'admin']:
            return jsonify({'message': 'Invalid user type'}), 400
        
        # Validate email format
        if '@' not in email or '.' not in email:
            return jsonify({'message': 'Invalid email format'}), 400
        
        # Validate password length
        if len(password) < 6:
            return jsonify({'message': 'Password must be at least 6 characters'}), 400
        
        # Validate name
        if len(fullname) < 2:
            return jsonify({'message': 'Please enter a valid full name'}), 400
        
        credentials = load_credentials()
        
        # Check if email already exists
        if find_user(email, user_type):
            return jsonify({'message': 'Email already registered'}), 409
        
        # Get users list
        user_key = f"{user_type}s"
        users_list = credentials.setdefault(user_key, [])
        
        # Create new user
        new_user = {
            'id': len(users_list) + 1,
            'email': email,
            'password': password,
            'name': fullname,
            'role': user_type,
            'created_at': datetime.now().isoformat()
        }
        
        # Add user to credentials
        users_list.append(new_user)
        credentials[user_key] = users_list
        
        # Save to file
        if save_credentials(credentials):
            return jsonify({
                'message': 'Account created successfully!',
                'id': new_user['id'],
                'email': new_user['email'],
                'name': new_user['name'],
                'role': user_type
            }), 201
        else:
            return jsonify({'message': 'Error saving user data'}), 500
            
    except Exception as e:
        print(f"Sign up error: {e}")
        return jsonify({'message': 'Server error during sign up'}), 500

@app.route("/api/credentials", methods=["GET"])
def get_credentials():
    """Get all credentials (for admin purposes only - add authentication in production)"""
    return jsonify(load_credentials()), 200

@app.route("/api/logout", methods=["POST"])
def logout():
    """Handle logout request"""
    try:
        # In a real application, you would invalidate the token here
        return jsonify({
            'message': 'Logged out successfully'
        }), 200
    except Exception as e:
        print(f"Logout error: {e}")
        return jsonify({'message': 'Server error during logout'}), 500

# ========== MAIN ROUTES ==========

@app.route("/")
def index():
    """Serve login page as entry point"""
    return render_template("login.html")

@app.route("/home")
def home():
    """Serve main home page"""
    return render_template("index.html")

@app.route("/admin")
def admin():
    return render_template("admin.html")

# ========== ERROR HANDLERS ==========

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Route not found'}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == "__main__":
    app.run(debug=True)

