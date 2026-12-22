from flask import Flask, render_template
from database.db_connection import get_db_connection

app = Flask(__name__)


@app.route("/")
def dashboard():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT * FROM server_metrics
        ORDER BY recorded_at DESC
        LIMIT 10
    """)

    metrics = cursor.fetchall()

    cursor.execute("""
        SELECT * FROM incidents
        ORDER BY created_at DESC
        LIMIT 10
    """)

    incidents = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "dashboard.html",
        metrics=metrics,
        incidents=incidents
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
