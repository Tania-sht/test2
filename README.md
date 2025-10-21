# User Authentication System

A Flask-based user authentication API - **SECURITY VULNERABILITIES FIXED**

## Critical Bug (FIXED)

**✓ FIXED: SQL Injection Vulnerabilities**

The application previously contained critical SQL injection vulnerabilities that have been resolved.

### What Was Fixed

Two critical SQL injection vulnerabilities were identified and patched:

1. **Login Endpoint** (`/login`) - app.py:63-64
2. **User Lookup Endpoint** (`/user/<username>`) - app.py:114-115

### The Original Bug

The application was using string concatenation to build SQL queries:

```python
# VULNERABLE CODE (BEFORE)
query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{hashed_password}'"
cursor.execute(query)
```

### The Fix

Replaced string concatenation with parameterized queries:

```python
# SECURE CODE (AFTER)
query = "SELECT * FROM users WHERE username = ? AND password = ?"
cursor.execute(query, (username, hashed_password))
```

### Impact of Original Vulnerability

Before the fix, attackers could:
- Bypass authentication with input: `admin' OR '1'='1' --`
- Extract all user data including passwords
- Modify or delete database records
- Escalate privileges

### Verification

Run `python test_fix.py` to verify the vulnerabilities are fixed and SQL injection is prevented.

## Setup

```bash
pip install -r requirements.txt
python app.py
```

## Test Users

- admin / admin123 (admin role)
- john / password123 (user role)
- alice / alice456 (user role)
