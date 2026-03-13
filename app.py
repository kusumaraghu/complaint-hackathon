from flask import Flask, render_template, redirect, request

app = Flask(__name__)

next_id = 1
complaints = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    global next_id

    text = request.form["text"]
    category = request.form["category"]
    priority = request.form["priority"]
    location = request.form["location"]

    complaints.append({
        "id": next_id,
        "text": text,
        "category": category,
        "priority": priority,
        "location": location,
        "status": "Pending"
    })

    next_id += 1

    return redirect("/")

    next_id += 1

    return redirect("/")

@app.route("/admin")
def admin():
    total = len(complaints)
    pending = len([c for c in complaints if c["status"]=="Pending"])
    resolved = len([c for c in complaints if c["status"]=="Resolved"])

    return render_template(
        "admin.html",
        complaints=complaints,
        total=total,
        pending=pending,
        resolved=resolved
    )

@app.route("/delete/<int:id>")
def delete(id):
    global complaints
    complaints = [c for c in complaints if c["id"] != id]
    return redirect("/admin")

@app.route("/resolve/<int:id>")
def resolve(id):
    for c in complaints:
        if c["id"] == id:
            c["status"] = "Resolved"
    return redirect("/admin")

@app.route("/progress/<int:id>")
def progress(id):
    for c in complaints:
        if c["id"] == id:
            c["status"] = "In Progress"
    return redirect("/admin")

if __name__ == "__main__":
    app.run(debug=True)