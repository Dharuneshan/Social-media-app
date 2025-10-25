# SocialHub - Social Media Web Application

A modern, full-featured social media platform built with Django, featuring user profiles, posts, comments, likes, and follow functionality.

![SocialHub Logo](socials/static/images/socialhub-logo.svg)

## 🌟 Features

### Core Functionality
- **User Authentication**: Secure signup, login, and logout system
- **User Profiles**: Customizable user profiles with profile pictures, bio, and personal information
- **Post Management**: Create, edit, delete, and view posts with rich text content
- **Image Upload**: Support for image uploads in posts and profile pictures
- **Social Interactions**: Like posts, comment on posts, and follow/unfollow users
- **Search Functionality**: Search for users by username
- **Dashboard**: Personal dashboard with statistics and activity overview
- **Responsive Design**: Mobile-friendly interface with modern UI/UX

### Advanced Features
- **Rich Text Editor**: CKEditor integration for enhanced post content
- **Image Management**: Automatic image resizing and optimization
- **User Suggestions**: AI-powered user recommendations
- **Activity Tracking**: Track posts, likes, followers, and following counts
- **Admin Panel**: Comprehensive admin interface for content management

## 🛠️ Technology Stack

### Backend
- **Django 5.2.7**: Web framework
- **Python 3.13**: Programming language
- **SQLite**: Database (development)
- **Django CKEditor**: Rich text editor
- **Django Crispy Forms**: Form styling
- **Django Filter**: Advanced filtering
- **Pillow**: Image processing

### Frontend
- **HTML5**: Markup
- **CSS3/SCSS**: Styling with modern features
- **Bootstrap 5.2.1**: UI framework
- **Font Awesome 6.2.0**: Icons
- **Unicons**: Additional icon set
- **JavaScript**: Interactive functionality

### Development Tools
- **Gunicorn**: WSGI server
- **Django Compressor**: Static file optimization
- **LibSass**: SCSS compilation

## 📁 Project Structure

```
Social-media-web-app-main/
├── socials/                          # Main Django project
│   ├── socials/                      # Project settings
│   │   ├── settings.py              # Django configuration
│   │   ├── urls.py                  # Main URL routing
│   │   ├── wsgi.py                  # WSGI configuration
│   │   └── asgi.py                  # ASGI configuration
│   ├── base/                        # Main application
│   │   ├── models.py                # Database models
│   │   ├── views.py                 # View functions and classes
│   │   ├── urls.py                  # App URL routing
│   │   ├── forms.py                 # Django forms
│   │   ├── admin.py                 # Admin configuration
│   │   ├── migrations/              # Database migrations
│   │   └── templates/base/          # HTML templates
│   │       ├── home.html            # Main feed page
│   │       ├── login.html           # Login page
│   │       ├── signup.html          # Registration page
│   │       ├── dashboard.html       # User dashboard
│   │       ├── profile.html         # Profile pages
│   │       └── ...                  # Other templates
│   ├── static/                      # Static files
│   │   ├── styles/                  # CSS/SCSS files
│   │   │   ├── home.scss            # Home page styles
│   │   │   ├── login.css            # Login page styles
│   │   │   ├── signup.css           # Signup page styles
│   │   │   └── ...                  # Other style files
│   │   └── images/                  # Static images
│   ├── media/                       # User uploaded files
│   │   ├── images/                  # Post images
│   │   └── profile_images/          # Profile pictures
│   ├── templates/                   # Global templates
│   │   └── main.html                # Base template
│   ├── manage.py                    # Django management script
│   └── db.sqlite3                   # SQLite database
├── env/                             # Virtual environment
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.13 or higher
- pip (Python package manager)
- Git

### Step 1: Clone the Repository
```bash
git clone https://github.com/Dharuneshan/SocialHub.git
cd SocialHub
```

### Step 2: Create Virtual Environment
```bash
python -m venv env
```

### Step 3: Activate Virtual Environment

**Windows:**
```bash
env\Scripts\activate
```

**macOS/Linux:**
```bash
source env/bin/activate
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### Step 7: Run Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 📊 Database Models

### User Profile Model
- **User**: One-to-one relationship with Django User
- **First Name**: User's first name
- **Last Name**: User's last name
- **Username**: Display username
- **Description**: Bio/description text
- **Profile Image**: Profile picture

### Post Model
- **Title**: Post title
- **Image**: Post image (optional)
- **Caption**: Rich text content
- **Author**: Foreign key to User
- **Location**: Post location
- **Post Date**: Creation timestamp
- **Likes Count**: Number of likes

### Social Features
- **FollowersCount**: Many-to-many relationship for following
- **LikePost**: Post likes tracking
- **Comment**: Post comments system

## 🎨 UI/UX Features

### Design System
- **Color Scheme**: Modern purple/blue gradient theme
- **Typography**: Clean, readable fonts
- **Layout**: Responsive grid system
- **Components**: Reusable UI components

### Key Pages
1. **Home Feed**: Main social media feed with posts
2. **Dashboard**: Personal statistics and quick actions
3. **Profile Pages**: User profiles with posts and stats
4. **Login/Signup**: Authentication pages with modern design
5. **Search**: User search functionality
6. **Post Creation**: Rich text editor for posts

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### Email Configuration
The application supports email functionality for password reset and notifications. Configure SMTP settings in `settings.py`.

## 🚀 Deployment

### Production Settings
1. Set `DEBUG = False`
2. Configure `ALLOWED_HOSTS`
3. Set up proper database (PostgreSQL recommended)
4. Configure static file serving
5. Set up media file storage
6. Configure email settings

### Using Gunicorn
```bash
gunicorn socials.wsgi:application --bind 0.0.0.0:8000
```

## 📱 API Endpoints

### Authentication
- `GET/POST /login/` - User login
- `GET/POST /signup/` - User registration
- `GET /logout/` - User logout

### User Management
- `GET /dashboard/` - User dashboard
- `GET/POST /create_profile_page/` - Create profile
- `GET/POST /<int:pk>/edit_profile_page/` - Edit profile
- `GET /<int:pk>/profile/` - View profile

### Posts
- `GET/POST /add_post/` - Create post
- `GET/POST /post/edit/<int:pk>/` - Edit post
- `GET /post/<int:pk>/remove/` - Delete post
- `GET /like-post` - Like/unlike post

### Social Features
- `GET/POST /follow/` - Follow/unfollow user
- `GET/POST /search/` - Search users
- `GET /friends/` - View all users

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Dharuneshan**
- GitHub: [@Dharuneshan](https://github.com/Dharuneshan)
- Portfolio: [Dharun Portfolio](https://github.com/Dharuneshan/Dharun-portfolio)

## 🙏 Acknowledgments

- Django community for the excellent framework
- Bootstrap team for the UI components
- Font Awesome for the icons
- All contributors and users of this project

## 📞 Support

If you have any questions or need help, please:
1. Check the [Issues](https://github.com/Dharuneshan/SocialHub/issues) page
2. Create a new issue if your problem isn't already reported
3. Contact the maintainer

---

**SocialHub** - Connecting people through technology! 🚀