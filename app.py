import os
from flask import Flask, render_template, request, flash, redirect, url_for
from flask_mail import Mail, Message

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'loop-art-studio-secret-key')

# Email configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.environ.get('MAIL_USERNAME')

mail = Mail(app)


@app.before_request
def redirect_to_https():
    """Redirect HTTP to HTTPS in production."""
    # Temporarily disabled until SSL certificate is active
    # Uncomment when https://www.loopartstudio.com works
    # if os.environ.get('PRODUCTION'):
    #     if request.headers.get('X-Forwarded-Proto', 'http') != 'https':
    #         return redirect(request.url.replace('http://', 'https://'), code=301)
    pass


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

    # Only send emails in production
    if os.environ.get('PRODUCTION'):
        try:
            msg = Message(
                subject=f"Loop Art Studio: {subject}",
                recipients=['najmabdr@gmail.com'],
                reply_to=email,
                body=f"""New contact form submission:

Name: {name}
Email: {email}
Phone: {phone}
Subject: {subject}

Message:
{message}
"""
            )
            mail.send(msg)
            flash(f"Thank you {name}! Your message has been sent. We'll get back to you soon.", "success")
        except Exception as e:
            flash("Sorry, there was an error sending your message. Please try again or email us directly.", "error")
    else:
        # Development mode - just show success message
        flash(f"Thank you {name}! Your message has been received. (Dev mode - email not sent)", "success")

    return redirect(request.referrer or url_for("about"))


if __name__ == "__main__":
    app.run(debug=True)
