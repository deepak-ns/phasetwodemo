@app.route("/user")
def get_user():
    username = request.args.get("name", "")
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    # DANGEROUS: direct string interpolation into SQL query
    query = "SELECT * FROM users WHERE username = '%s'" % username
    cur.execute(query)
    rows = cur.fetchall()
    conn.close()
    return str(rows)