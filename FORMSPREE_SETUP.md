# Contact Form Setup with Formspree

The contact forms use Formspree, a free service that handles email sending without requiring any backend configuration.

## Setup Instructions:

1. **Go to Formspree**: Visit https://formspree.io/

2. **Create a free account** with your email (shallal.bader@gmail.com)

3. **Create a new form**:
   - Click "New Form"
   - Enter a form name (e.g., "Loop Art Studio Contact")
   - Set the email to: `shallal.bader@gmail.com`
   - Click "Create Form"

4. **Get your Form ID**:
   - After creating the form, you'll see a form endpoint like: `https://formspree.io/f/xyzabc123`
   - The part after `/f/` is your Form ID (e.g., `xyzabc123`)

5. **Update your website**:
   - Open `templates/labs.html`
   - Find the line: `<form method="POST" action="https://formspree.io/f/YOUR_FORM_ID"`
   - Replace `YOUR_FORM_ID` with your actual Form ID
   - Do the same in `templates/about.html`

6. **Test it**:
   - Run your Flask app
   - Fill out the contact form
   - You should receive an email at shallal.bader@gmail.com!

## How It Works:

- User fills in the form with their name, email, subject, and message
- When they click "Send Message", the form is submitted to Formspree
- Formspree sends an email to shallal.bader@gmail.com with all the details
- The user's email is included so you can reply directly to them
- After submission, users see a "Thank you" page from Formspree

## Free Tier:

- 50 submissions per month (free forever)
- Email notifications
- Spam filtering
- No credit card required

That's it! No email passwords or SMTP configuration needed.
