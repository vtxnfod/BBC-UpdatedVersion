# 1news.uz — News Web Portal (BBC-UpdatedVersion)

A full-featured news web portal built with **Django**, designed for publishing articles, managing categories, and engaging readers through threaded comments, phone-based authentication, and a Telegram-integrated contact system.

---

## Key Features

### Content & Navigation
- **Dynamic Homepage:** Displays latest news, thematic sections (Uzbekistan, Culture, etc.), popular stories, and live comment counts pulled directly from the database.
- **Categories & Pagination:** Database-driven navigation bar and category pages filtered by `slug` with reusable pagination.
- **Article Detail Pages:** Renders full article content, image galleries, normalized hashtags, related and popular stories, and automatically redirects missing articles to the homepage.
- **Search:** Keyword and hashtag search across news articles with paginated results.

### Authentication & Security
- **Custom User Model:** Phone-number-based user authentication replacing standard username login.
- **Telegram OTP Verification:** Registration and login flows powered by one-time passwords (OTP) delivered via Telegram, complete with code expiration and attempt-limit handling.
- **Registration Validation:** Validates user age and password confirmation during sign-up.

### Interactivity & Integrations
- **Threaded Comments:** Allows authenticated readers to post comments and reply to existing discussions on article pages.
- **Contact Form with Telegram Notifications:** Saves user inquiries categorized by contact themes to the database and forwards submissions directly to Telegram via environment-configured bot credentials.
- **Live Currency Rates:** Displays up-to-date exchange rates in the site header and article context with upward/downward rate change indicators.
- **Admin Dashboard:** Customized administrative interface powered by **Django Unfold** for managing news, categories (with per-category post counts), media galleries, comments, and contact submissions.

---

## Tech Stack

- **Backend:** Python, Django, Django REST Framework, `methodism`
- **Admin Interface:** Django Unfold
- **Frontend:** Django Templates (modular base layout and reusable partials), Tailwind CSS, HTML5, CSS3, JavaScript
- **Integrations:** Telegram Bot API (OTP delivery & contact notifications), Currency Exchange Rate API
- **Timezone:** `Asia/Tashkent`

---

## Project Structure

```text
BBC-UpdatedVersion/
├── manage.py               # Django project management entry point
├── requirements.txt        # Pinned Python dependencies
├── media/                  # Uploaded news images and media assets
├── static/                 # Static files (CSS, JS, custom SVG artwork)
├── templates/              # Base layout, shared partials (header, footer, pagination), and page templates
└── SA/                     # Core application (models, views, forms, URLs, context processors)


Installation & Local Setup
1. Clone the repository
git clone [https://github.com/vtxnfod/BBC-UpdatedVersion.git](https://github.com/vtxnfod/BBC-UpdatedVersion.git)
cd BBC-UpdatedVersion

2. Create and activate a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux / macOS:
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Configure environment variables
Create a .env file in the project root and set the required configuration variables (Django secret key and Telegram Bot API credentials for OTP and contact notifications):
SECRET_KEY=your_django_secret_key
DEBUG=True
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
TELEGRAM_CHAT_ID=your_target_chat_id

5. Run migrations and create a superuser
python manage.py migrate
python manage.py createsuperuser

6. Start the development server
python manage.py runserver
The portal will be available at http://127.0.0.1:8000/ and the admin panel at http://127.0.0.1:8000/admin/.

*Contributors*
SalohDev (s.a.komilov@gmail.com) — Database models, dynamic news/category/article views, pagination, comment system, contact form with Telegram alerts, template refactoring, and global context processors.
skyVSEVEN (abdulboismahmadiyorov324@gmail.com) — Custom phone-number user model, Telegram OTP authentication, registration validation, dynamic category navigation, admin refinements, and header/search updates.
