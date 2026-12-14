def get_user_by_name(username: str) -> list:
    """VULNERABLE: SQL injection via string concatenation."""
    conn = sqlite3.connect("app.db")
    cur = conn.cursor()
    # DANGEROUS: user-controlled input directly in query
    cur.execute("SELECT * FROM users WHERE name = '" + username + "'")
    result = cur.fetchall()
    conn.close()
    return result