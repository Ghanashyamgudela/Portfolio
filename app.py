from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route("/")
def home():
    projects = [
        {"title": "Arudino Driven Underground Cable Fault Detection", "desc": "Designed and implemented a prototype system to detect faults in underground electrical cables using an Arduino microcontroller."},
        {"title": "Alarm Clock Project", "desc": "Developed a fully functional Alarm Clock application using Python, Tkinter, and Pygame, providing a graphical user interface for setting and managing alarms."},
        {"title": "Clone of Kidbea website", "desc": "Developed a full-featured front-end clone of the Kidbea website, replicating its layout, design, and user interface using HTML, CSS, and Bootstrap, focusing on responsive design and interactive elements.."},
        {"title": "Walmart Sales Data Analysis & Dashboard", "desc": "Analyzed Walmart sales data using Python and built an interactive Power BI dashboard to visualize key insights on branch performance."}
    ]
    skills = ["HTML", "CSS", "JavaScript", "MYSQL","Python","Bootstrap", "C++","Excel","Power BI", "C"]
    return render_template("index.html", name="Ghana Shyam Gudela", degree="Python Full Stack Trainee",
                           skills=skills, projects=projects)

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    flash(f"Thanks {name}, I’ll get back to you soon!", "success")
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
