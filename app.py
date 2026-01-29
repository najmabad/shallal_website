from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'loop-art-studio-secret-key'


@app.route("/")
def home():
    """Home page with bio section."""
    return render_template("home.html")


@app.route("/gallery")
def gallery():
    """Gallery page showing art projects."""
    # Sample projects - replace with your sister's actual work
    projects = [
        {
            "title": "Watercolor Landscape",
            "image": "project1.jpg",
            "description": "A serene mountain landscape in watercolors",
        },
        {
            "title": "Abstract Expression",
            "image": "project2.jpg",
            "description": "Bold colors and dynamic shapes",
        },
        {
            "title": "Portrait Study",
            "image": "project3.jpg",
            "description": "Charcoal portrait techniques",
        },
    ]
    return render_template("gallery.html", projects=projects)


@app.route("/about")
def about():
    """About page with founder's story."""
    return render_template("about.html")


@app.route("/labs")
def labs():
    """Labs page showing current workshops and kids art lab pitch."""
    # Current labs offered - update as needed
    current_labs = [
        {
            "name": "Watercolor Basics",
            "duration": "6 weeks",
            "level": "Beginner",
            "description": "Learn fundamental watercolor techniques",
        },
        {
            "name": "Acrylic Painting",
            "duration": "8 weeks",
            "level": "Intermediate",
            "description": "Explore vibrant acrylic painting methods",
        },
    ]
    return render_template("labs.html", current_labs=current_labs)


@app.route("/contacts")
def contacts():
    """Redirect old contacts URL to about page."""
    return redirect(url_for('about') + '#contact')


@app.route("/contact", methods=["POST"])
def contact():
    """Handle contact form submissions."""
    name = request.form.get("name")
    email = request.form.get("email")
    phone = request.form.get("phone")
    subject = request.form.get("subject")
    message = request.form.get("message")

    # For now, just flash a success message
    # In production, you would send an email or save to database
    flash(f"Thank you {name}! Your message has been received. We'll get back to you soon.", "success")

    return redirect(request.referrer or url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
