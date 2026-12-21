from flask import Flask, jsonify, request
import pymysql
import os

app = Flask(__name__)


@app.route("/")
def home():
    return "AWS Three-Tier Architecture Running Successfully!"


@app.route("/health")
def health():
    return "OK", 200


def get_connection():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        port=int(os.environ.get("DB_PORT", "3306")),
        connect_timeout=10,
        cursorclass=pymysql.cursors.DictCursor
    )


@app.route("/users")
def users():
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT id, name FROM users")
            data = cursor.fetchall()
        return jsonify(data)
    finally:
        connection.close()


@app.route("/submit", methods=["POST"])
def submit_feedback():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    name = data.get("name")
    email = data.get("email")
    feedback = data.get("feedback")

    if not all(
        isinstance(v, str) and v.strip()
        for v in (name, email, feedback)
    ):
        return jsonify({"error": "All fields are required"}), 400

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO feedback (name, email, feedback) VALUES (%s, %s, %s)",
                (name, email, feedback)
            )
        connection.commit()
    finally:
        connection.close()

    return jsonify({
        "message": "Feedback submitted successfully!"
    }), 201


@app.route("/feedback")
def feedback_form():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>AWS Three-Tier Feedback</title>
        <meta name="viewport"
              content="width=device-width, initial-scale=1">
    </head>
    <body style="font-family:Arial;max-width:500px;margin:50px auto;padding:20px;">
        <h2>AWS Three-Tier Architecture</h2>
        <h3>Feedback Form</h3>

        <form id="form">
            <input name="name" placeholder="Your Name" required
            style="width:100%;padding:12px;box-sizing:border-box;"><p></p>

            <input name="email" type="email" placeholder="Your Email" required
            style="width:100%;padding:12px;box-sizing:border-box;"><p></p>

            <textarea name="feedback" placeholder="Your Feedback" required
            style="width:100%;padding:12px;box-sizing:border-box;"></textarea><p></p>

            <button type="submit">Submit Feedback</button>
        </form>

        <p id="result"></p>

        <script>
        document.getElementById("form").onsubmit = async function(e) {
            e.preventDefault();
            const f = new FormData(this);

            try {
                const r = await fetch("/submit", {
                    method: "POST",
                    headers: {"Content-Type": "application/json"},
                    body: JSON.stringify(Object.fromEntries(f))
                });

                document.getElementById("result").textContent =
                    r.ok ? "Feedback submitted successfully!" : "Submission failed";

            } catch (err) {
                document.getElementById("result").textContent =
                    "Connection error";
            }
        };
        </script>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
