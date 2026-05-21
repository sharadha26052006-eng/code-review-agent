 # Realistic fake PRs so you don't need a real GitHub repo for demo

FAKE_PRS = [
    {
        "title": "Add user authentication",
        "author": "alex_dev",
        "additions": 45,
        "deletions": 5,
        "files": [{
            "filename": "auth.py",
            "patch": """
+def login(username, password):
+    user = db.query(f"SELECT * FROM users WHERE username='{username}'")
+    if user and user.password == password:
+        return True
""",
            "additions": 45,
            "deletions": 5
        }]
    },
    {
        "title": "Fix login bug",
        "author": "alex_dev",
        "additions": 20,
        "deletions": 8,
        "files": [{
            "filename": "auth.py",
            "patch": """
+def login(username, password):
+    user = db.query("SELECT * FROM users WHERE username=?", username)
+    if user and check_password_hash(user.password, password):
+        return generate_token(user)
""",
            "additions": 20,
            "deletions": 8
        }]
    }
]
