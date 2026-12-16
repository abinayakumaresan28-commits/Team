from flask import Flask, render_template, request
import re

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    error = None

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        course = request.form["course"]

        # Check email format
        email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.(com|in|org|edu)$"

        if not re.match(email_pattern, email):
            error = "Please enter a valid email address (example: student@gmail.com)."
            return render_template("form.html", error=error)

        return render_template(
            "result.html",
            name=name,
            email=email,
            course=course
        )

    return render_template("form.html", error=error)


if __name__ == "__main__":
    app.run(debug=True)