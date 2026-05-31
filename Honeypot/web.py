from flask import Flask
import sqlite3

app = Flask(__name__)

DB_PATH = "database/attacks.db"

@app.route("/")
def index():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM attacks
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    html = """
    <h1>SSH Honeypot Dashboard</h1>

    <table border='1'>
        <tr>
            <th>ID</th>
            <th>IP</th>
            <th>Username</th>
            <th>Password</th>
            <th>Command</th>
            <th>Time</th>
        </tr>
    """

    for row in rows:

        html += f"""
        <tr>
            <td>{row[0]}</td>
            <td>{row[1]}</td>
            <td>{row[2]}</td>
            <td>{row[3]}</td>
            <td>{row[4]}</td>
            <td>{row[5]}</td>
        </tr>
        """

    html += "</table>"

    return html

if __name__ == "__main__":
    app.run(debug=True)