#!/usr/bin/env python3
"""
WAVS Demo Script

This script demonstrates the vulnerability detection capabilities of WAVS
by setting up a simple vulnerable Flask application for testing.

Usage:
    python demo.py

Then scan http://localhost:5000 with WAVS to see detected vulnerabilities.
"""

from flask import Flask, request, render_template_string, redirect, url_for
import sqlite3
import os
import threading
import time

app = Flask(__name__)

# Simple in-memory database setup
def init_db():
    conn = sqlite3.connect(':memory:', check_same_thread=False)
    conn.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT,
            email TEXT
        )
    ''')
    conn.execute('''
        INSERT INTO users (username, password, email) 
        VALUES ('admin', 'password123', 'admin@example.com')
    ''')
    conn.execute('''
        INSERT INTO users (username, password, email) 
        VALUES ('user', 'userpass', 'user@example.com')
    ''')
    conn.commit()
    return conn

db = init_db()

# Vulnerable endpoints for demonstration

@app.route('/')
def index():
    return render_template_string('''
    <!DOCTYPE html>
    <html>
    <head>
        <title>WAVS Demo - Vulnerable Web App</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .container { max-width: 800px; margin: 0 auto; }
            .vulnerability { background: #fff3cd; padding: 15px; margin: 10px 0; border-radius: 5px; }
            .form-group { margin: 15px 0; }
            input, textarea { padding: 8px; margin: 5px; }
            button { padding: 10px 20px; background: #007bff; color: white; border: none; border-radius: 3px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>WAVS Demo - Vulnerable Web Application</h1>
            <p><strong>⚠️ WARNING:</strong> This is a deliberately vulnerable application for testing WAVS. 
               Do not deploy this in production!</p>
            
            <div class="vulnerability">
                <h3>🔍 Test Endpoints Available:</h3>
                <ul>
                    <li><a href="/search">Search (XSS Vulnerable)</a></li>
                    <li><a href="/login">Login (SQL Injection Vulnerable)</a></li>
                    <li><a href="/profile">Profile Update (CSRF Vulnerable)</a></li>
                    <li><a href="/file">File Reader (LFI Vulnerable)</a></li>
                </ul>
            </div>
            
            <div class="vulnerability">
                <h3>📋 How to Test with WAVS:</h3>
                <ol>
                    <li>Start WAVS application</li>
                    <li>Enter target URL: <code>http://localhost:5000</code></li>
                    <li>Select payload categories: XSS, SQLi, CSRF, LFI</li>
                    <li>Set crawl depth: 2</li>
                    <li>Confirm permissions and start scan</li>
                </ol>
            </div>
        </div>
    </body>
    </html>
    ''')

@app.route('/search')
def search():
    query = request.args.get('q', '')
    # Vulnerable to XSS - directly reflects user input
    return render_template_string('''
    <!DOCTYPE html>
    <html>
    <head><title>Search Results</title></head>
    <body>
        <h1>Search Results</h1>
        <form method="GET">
            <input type="text" name="q" value="{{ query }}" placeholder="Search...">
            <button type="submit">Search</button>
        </form>
        <div>
            <h3>Results for: {{ query|safe }}</h3>
            <p>No results found for your search.</p>
        </div>
    </body>
    </html>
    ''', query=query)

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        # Vulnerable to SQL Injection - directly concatenates user input
        try:
            query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
            cursor = db.execute(query)
            user = cursor.fetchone()
            
            if user:
                return f"Welcome, {user[1]}!"
            else:
                error = "Invalid credentials"
        except Exception as e:
            # This will expose SQL errors for testing
            error = f"Database error: {str(e)}"
    
    return render_template_string('''
    <!DOCTYPE html>
    <html>
    <head><title>Login</title></head>
    <body>
        <h1>Login</h1>
        {% if error %}
            <div style="color: red;">{{ error }}</div>
        {% endif %}
        <form method="POST">
            <div>
                <label>Username:</label><br>
                <input type="text" name="username" required>
            </div>
            <div>
                <label>Password:</label><br>
                <input type="password" name="password" required>
            </div>
            <div>
                <button type="submit">Login</button>
            </div>
        </form>
    </body>
    </html>
    ''', error=error)

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    message = None
    if request.method == 'POST':
        # Vulnerable to CSRF - no token validation
        username = request.form.get('username', '')
        email = request.form.get('email', '')
        message = f"Profile updated for {username} ({email})"
    
    return render_template_string('''
    <!DOCTYPE html>
    <html>
    <head><title>Profile Update</title></head>
    <body>
        <h1>Update Profile</h1>
        {% if message %}
            <div style="color: green;">{{ message }}</div>
        {% endif %}
        <!-- CSRF Vulnerable Form - No CSRF token -->
        <form method="POST">
            <div>
                <label>Username:</label><br>
                <input type="text" name="username" value="admin">
            </div>
            <div>
                <label>Email:</label><br>
                <input type="email" name="email" value="admin@example.com">
            </div>
            <div>
                <button type="submit">Update Profile</button>
            </div>
        </form>
    </body>
    </html>
    ''', message=message)

@app.route('/file')
def file_reader():
    filename = request.args.get('file', 'welcome.txt')
    content = "File not found"
    
    try:
        # Vulnerable to LFI - directly uses user input for file path
        with open(filename, 'r') as f:
            content = f.read()
    except Exception as e:
        content = f"Error reading file: {str(e)}"
    
    return render_template_string('''
    <!DOCTYPE html>
    <html>
    <head><title>File Reader</title></head>
    <body>
        <h1>File Reader</h1>
        <form method="GET">
            <input type="text" name="file" value="{{ filename }}" placeholder="Enter filename">
            <button type="submit">Read File</button>
        </form>
        <div>
            <h3>File Contents:</h3>
            <pre>{{ content }}</pre>
        </div>
        <div>
            <p><strong>Try these files:</strong></p>
            <ul>
                <li><a href="?file=welcome.txt">welcome.txt</a></li>
                <li><a href="?file=../../../etc/passwd">../../../etc/passwd</a> (LFI test)</li>
                <li><a href="?file=../../../../windows/system32/drivers/etc/hosts">Windows hosts file</a> (LFI test)</li>
            </ul>
        </div>
    </body>
    </html>
    ''', filename=filename, content=content)

# Create a sample file for testing
@app.before_first_request
def create_sample_file():
    with open('welcome.txt', 'w') as f:
        f.write('''Welcome to the WAVS Demo Application!

This is a sample file that can be read through the file reader endpoint.

This application contains intentional vulnerabilities for testing:
- XSS in search functionality
- SQL Injection in login form  
- CSRF in profile update
- LFI in file reader

Please use responsibly for security testing only!
''')

if __name__ == '__main__':
    print("=" * 60)
    print("WAVS Demo - Vulnerable Web Application")
    print("=" * 60)
    print("Starting vulnerable web application on http://localhost:5000")
    print("")
    print("⚠️  WARNING: This application contains intentional vulnerabilities!")
    print("   Only use for testing WAVS vulnerability detection.")
    print("   Do not deploy this application in production!")
    print("")
    print("🔍 To test with WAVS:")
    print("   1. Start WAVS application")
    print("   2. Scan target: http://localhost:5000")
    print("   3. Enable all payload categories")
    print("   4. Set crawl depth to 2")
    print("")
    print("Expected findings:")
    print("   - XSS in /search endpoint")
    print("   - SQL Injection in /login endpoint")
    print("   - CSRF vulnerability in /profile endpoint")
    print("   - LFI in /file endpoint")
    print("=" * 60)
    
    # Create sample file
    with open('welcome.txt', 'w') as f:
        f.write('''Welcome to the WAVS Demo Application!

This is a sample file that can be read through the file reader endpoint.

This application contains intentional vulnerabilities for testing:
- XSS in search functionality
- SQL Injection in login form  
- CSRF in profile update
- LFI in file reader

Please use responsibly for security testing only!
''')
    
    app.run(host='0.0.0.0', port=5000, debug=True)
