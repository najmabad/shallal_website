# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Loop Art Studio website - a Flask-based website for advertising art classes. Features a bio section, art gallery, and labs/classes information including a kids art lab taught in English.

## Development Commands

```bash
# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run development server
python app.py
# Site will be available at http://127.0.0.1:5000
```

## Architecture

- **app.py** - Main Flask application with routes for home, gallery, and labs pages
- **templates/** - Jinja2 HTML templates
  - `base.html` - Base layout with navigation and footer
  - `home.html` - Home page with bio section
  - `gallery.html` - Art projects gallery
  - `labs.html` - Current labs and featured kids art lab
- **static/** - Static assets
  - `css/style.css` - Custom styling (uses Bootstrap 5 via CDN)
  - `images/` - Place artwork images here

## Customization

- Update bio content in `templates/home.html`
- Add gallery images to `static/images/` and update the `projects` list in `app.py`
- Modify labs/classes in the `current_labs` list in `app.py`
- Contact information is in `templates/labs.html`
