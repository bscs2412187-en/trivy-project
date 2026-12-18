from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
students = []  # in-memory list, enough for the lab


@app.route("/")
def index():
    return render_template("index.html", students=students)


@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("name", "").strip()
    course = request.form.get("course", "").strip()
    if name and course:
        students.append({"name": name, "course": course})
        app.logger.info("Added student: %s", name)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
