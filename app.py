"""
User Authentication System
A simple Flask-based authentication API
"""

from flask import Flask, request, jsonify
import sqlite3
import hashlib

app = Flask(__name__)
DATABASE = 'users.db'


def init_db():
    """Initialize the database with a users table"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            email TEXT,
            role TEXT DEFAULT 'user'
        )
    ''')

    # Add some sample users
    cursor.execute("DELETE FROM users")
    users = [
        ('admin', hashlib.md5('admin123'.encode()).hexdigest(), 'admin@example.com', 'admin'),
        ('john', hashlib.md5('password123'.encode()).hexdigest(), 'john@example.com', 'user'),
        ('alice', hashlib.md5('alice456'.encode()).hexdigest(), 'alice@example.com', 'user')
    ]

    for username, password, email, role in users:
        cursor.execute(
            "INSERT INTO users (username, password, email, role) VALUES (?, ?, ?, ?)",
            (username, password, email, role)
        )

    conn.commit()
    conn.close()


@app.route('/login', methods=['POST'])
def login():
    """
    Login endpoint - authenticates users
    FIXED: Using parameterized queries to prevent SQL injection
    """
    data = request.get_json()
    username = data.get('username', '')
    password = data.get('password', '')

    # Hash the password
    hashed_password = hashlib.md5(password.encode()).hexdigest()

    # FIXED: Using parameterized query to prevent SQL injection
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, hashed_password))

    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'user': {
                'id': user[0],
                'username': user[1],
                'email': user[3],
                'role': user[4]
            }
        }), 200
    else:
        return jsonify({
            'success': False,
            'message': 'Invalid credentials'
        }), 401


@app.route('/users', methods=['GET'])
def get_users():
    """Get all users - admin only"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, email, role FROM users")
    users = cursor.fetchall()
    conn.close()

    return jsonify({
        'users': [
            {'id': u[0], 'username': u[1], 'email': u[2], 'role': u[3]}
            for u in users
        ]
    }), 200


@app.route('/user/<username>', methods=['GET'])
def get_user(username):
    """
    Get user by username
    FIXED: Using parameterized queries to prevent SQL injection
    """
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # FIXED: Using parameterized query to prevent SQL injection
    query = "SELECT id, username, email, role FROM users WHERE username = ?"
    cursor.execute(query, (username,))

    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({
            'user': {
                'id': user[0],
                'username': user[1],
                'email': user[2],
                'role': user[3]
            }
        }), 200
    else:
        return jsonify({'error': 'User not found'}), 404


if __name__ == '__main__':
    init_db()
    print("Database initialized with sample users:")
    print("- admin / admin123 (admin)")
    print("- john / password123 (user)")
    print("- alice / alice456 (user)")
    print("\nStarting server on http://localhost:5000")
    app.run(debug=True, port=5000)
