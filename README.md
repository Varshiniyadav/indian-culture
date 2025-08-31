# Vibrance of India - Indian Heritage Project

A comprehensive web application showcasing the rich cultural heritage of India, built with Flask and featuring interactive content about festivals, monuments, traditions, and more.

## 🌟 Features

### Cultural Exploration
- **Festivals**: Detailed information about Indian festivals throughout the year with beautiful imagery
- **Monuments**: Comprehensive guide to India's historical monuments and heritage sites
- **Dance Forms**: Showcase of traditional Indian dance forms
- **Music**: Exploration of Indian classical and folk music traditions
- **Languages**: Information about India's diverse linguistic heritage
- **Literature & Philosophy**: Indian literary traditions and philosophical schools
- **Religion & Mythology**: Overview of India's spiritual traditions
- **Cuisine**: Traditional Indian culinary heritage

### Interactive Features
- **Share Your Story**: Community feature allowing users to share their cultural experiences
- **Story Gallery**: View and manage community-shared stories
- **Dynamic Content**: Animated backgrounds and interactive elements
- **Responsive Design**: Mobile-friendly interface

### Technical Features
- Flask-based web application
- Template-based architecture
- Static file serving for images and videos
- Form handling and validation
- Flash messaging system
- Community story management


### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project**
   ```bash
   cd indian_heritage_project
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   Open your web browser and navigate to `http://localhost:5000`

## 📁 Project Structure

```
indian_heritage_project/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── reset.txt             # Database reset script
├── static/               # Static assets
│   ├── images/           # Image gallery (100+ cultural images)
│   │   ├── a1.jpg - a54.jpg    # Festival and cultural images
│   │   ├── b1.jpg - b24.jpg    # Monument images
│   │   ├── c1.jpg - c14.jpg    # Dance and music images
│   │   ├── d1.jpg - d3.jpg     # Additional cultural images
│   │   ├── e1.jpg - e7.jpg     # Religious and spiritual images
│   │   └── f1.jpg - f10.jpg    # Cuisine and lifestyle images
│   └── v1.mp4            # Background video for homepage
└── templates/            # HTML templates
    ├── home.html         # Landing page with video background
    ├── about.html        # Main navigation page
    ├── styles.css        # Global styles
    └── culture/          # Cultural content pages
        ├── festivals.html      # Festival celebrations
        ├── monuments.html      # Historical monuments
        ├── danceforms.html     # Traditional dances
        ├── music.html          # Musical traditions
        ├── language.html       # Linguistic diversity
        ├── literature.html     # Literary heritage
        ├── philosophy.html     # Philosophical traditions
        ├── religion.html       # Religious practices
        ├── cuisine.html        # Culinary traditions
        ├── art.html           # Visual arts
        ├── sports.html        # Traditional sports
        ├── folklore.html      # Folk traditions
        ├── blogs_and_articles.html  # Articles section
        ├── share_your_story.html    # Story submission form
        └── stories.html       # Community stories display
```



### Home Page (`/`)
- Stunning video background showcasing Indian culture
- Animated title with color-changing effects
- Rotating inspirational quotes about India
- Call-to-action button to explore content

### About Page (`/about`)
- Central navigation hub with animated background slideshow
- Links to all cultural sections
- Responsive design with hover effects

### Cultural Sections
- **Festivals** (`/culture/festivals`): 20+ major Indian festivals with detailed descriptions
- **Monuments** (`/culture/monuments`): 25+ UNESCO World Heritage sites and historical monuments
- **Dance Forms** (`/culture/danceforms`): Classical and folk dance traditions
- **Music** (`/culture/music`): Classical, folk, and contemporary music forms
- **Languages** (`/culture/language`): India's linguistic diversity
- **Philosophy** (`/culture/philosophy`): Ancient and modern philosophical schools
- **Religion** (`/culture/religion`): Major religious traditions
- **Cuisine** (`/culture/wildlife`): Regional culinary specialties

### Community Features
- **Share Story** (`/culture/share_your_story`): Form to submit personal cultural experiences
- **Stories Gallery** (`/culture/stories`): View and manage community stories
- **Delete Stories** (`/culture/delete_story/<id>`): Story management functionality

## 🛠️ Technical Details

### Backend (Flask)
- **Framework**: Flask 2.x
- **Template Engine**: Jinja2
- **Form Handling**: Flask request handling
- **Session Management**: Flask sessions with flash messaging
- **Data Storage**: In-memory storage (suitable for development)

### Frontend
- **Styling**: Custom CSS with animations and transitions
- **Fonts**: Google Fonts (Playfair Display)
- **Responsive Design**: Mobile-first approach
- **Interactive Elements**: Hover effects, animations, and dynamic content
- **Media**: Video backgrounds and image galleries

### Assets
- **Images**: 100+ high-quality cultural images organized by category
- **Video**: Background video for immersive homepage experience
- **Responsive**: All images optimized for web display

## 🔧 Configuration

### Environment Setup
The application uses a hardcoded secret key for development. For production deployment:

1. Set environment variables:
   ```bash
   export FLASK_ENV=production
   export SECRET_KEY=your-secure-secret-key
   ```

2. Update `app.py` to use environment variables:
   ```python
   import os
   app.secret_key = os.environ.get('SECRET_KEY', 'fallback-key')
   ```

### Database Configuration
Currently uses in-memory storage. For production, consider:
- SQLite for simple deployments
- PostgreSQL or MySQL for scalable solutions
- MongoDB for document-based storage

## 🚀 Deployment

### Local Development
```bash
python app.py
```
Access at `http://localhost:5000`

### Production Deployment Options

#### 1. Heroku
```bash
# Create Procfile
echo "web: python app.py" > Procfile

# Deploy
git init
git add .
git commit -m "Initial commit"
heroku create your-app-name
git push heroku main
```

#### 2. AWS EC2
- Upload project files
- Install Python and dependencies
- Configure reverse proxy (nginx)
- Use gunicorn for production server

#### 3. Docker
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```

 Usage Examples

### Viewing Cultural Content
1. Start from the homepage with its immersive video background
2. Click "Explore Now" to access the main navigation
3. Select any cultural category to explore detailed content
4. Each section features rich imagery and comprehensive information

### Sharing Stories
1. Navigate to "Share your story" from the about page
2. Fill in your name, email, story title, and content
3. Submit to add your story to the community gallery
4. View all stories in the "Stories" section

### Managing Content
- Stories can be deleted using the delete button in the stories gallery
- Form validation ensures all required fields are completed
- Flash messages provide user feedback for all actions

## Contributing

### Adding New Cultural Content
1. Add new images to the appropriate `static/images/` directory
2. Create new HTML templates in `templates/culture/`
3. Add corresponding routes in `app.py`
4. Update navigation links in `about.html`

### Improving Functionality
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Cultural content sourced from various Indian heritage resources
- Images represent the diverse cultural landscape of India
- Built with love for preserving and sharing Indian heritage




**Vibrance of India** - Celebrating the timeless heritage and vibrant culture of incredible India! 🇮🇳