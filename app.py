import os
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-key-change-in-production')

# Temporary storage for stories (use a database in production)
stories_list = []  # Renamed variable to avoid conflict with template variable 'stories'

# Home page route
@app.route('/')
def home():
    return render_template('home.html')

# About page route
@app.route('/about')
def about():
    return render_template('about.html')

# Routes for specific cultural topics
@app.route('/culture/<topic>')
def culture_topic(topic):
    valid_topics = ['festivals', 'monuments', 'language', 'danceforms', 'music', 'philosophy', 'religion', 'wildlife']
    if topic in valid_topics:
        return render_template(f'culture/{topic}.html')
    return redirect(url_for('about'))

# Routes for additional pages
@app.route('/culture/blogs-and-articles')
def blogs_and_articles():
    return render_template('culture/blogs_and_articles.html')

@app.route('/culture/share_your_story', methods=['GET', 'POST'])
def share_your_story():
    if request.method == 'POST':
        name = request.form.get("name")
        email = request.form.get("email")
        title = request.form.get("title")
        story = request.form.get("story")
        
        if not (name and name.strip() and email and email.strip() and title and title.strip() and story and story.strip()):
            flash("All fields are required!", "error")
            return redirect(url_for("share_your_story"))
        
        # Add story to the list
        stories_list.append({"name": name, "email": email, "title": title, "content": story})
        flash("Your story has been submitted successfully!", "success")
        return redirect(url_for("stories"))
    
    return render_template('culture/share_your_story.html')
@app.route('/culture/stories')
def stories():
    # Pass the stories_list as a context variable to the template
    return render_template('culture/stories.html', stories=stories_list)

@app.route('/culture/delete_story/<int:story_id>', methods=['POST'])
def delete_story(story_id):
    if 0 <= story_id < len(stories_list):
        stories_list.pop(story_id)
        flash("Story has been deleted successfully!", "success")
    else:
        flash("Story not found!", "error")
    return redirect(url_for('stories'))

if __name__ == "__main__":
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode)
