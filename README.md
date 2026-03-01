Django News Project
===================

This is a Django-based news portal application integrated with your existing HTML templates and CSS.

Project Structure:
------------------
- config/          - Django project configuration
- news/            - Django news app (models, views, URLs)
- templates/       - HTML templates (with Django template tags)
- static/          - Static files (CSS, images)
  - css/style.css
  - img/           - Project images

Getting Started:
----------------

1. Activate the virtual environment:
   On Windows:
   venv\Scripts\activate

2. **Install Django and Pillow (if not already installed):**
   ```
   pip install django pillow
   ```

3. Apply migrations:
   python manage.py migrate

4. Create admin superuser (optional):
   python manage.py createsuperuser

5. Add some sample news data via Django admin:
   http://localhost:8000/admin/

6. Run the development server:
   python manage.py runserver

7. Access the application:
   http://localhost:8000/

Models:
-------

Category:
- name (CharField)
- created_at (DateTimeField)

News:
- title (CharField)
- content (TextField)
- category (ForeignKey to Category)
- created_at (DateTimeField)
- updated_at (DateTimeField)
- is_featured (BooleanField)

URLs:
-----
- /                  - Homepage
- /all-news/         - All news
- /news/<id>/        - Single news article
- /category/<id>/    - News by category
- /categories/       - All categories
- /search/?q=query   - Search results
- /search-page/      - Search page
- /admin/            - Django admin

Templates:
----------
- base.html              - Base template with header/footer
- index.html             - Homepage
- all-news.html          - All news listing
- news-by-category.html  - Category news
- read-news.html         - Single article
- search.html            - Search form
- search-results.html    - Search results

Static & Media Files Setup:
---------------------------
Copy your image files from `/img/` to `/static/img/` so they’re served as
static assets (icons, logos, placeholders). A gray placeholder is already
provided as `static/img/gray-template.png`.

Additionally, user-uploaded images are stored under `MEDIA_ROOT` (default
`media/` folder). Make sure the folder exists and Django can write to it. When
running the development server, media files are served automatically thanks to
`config/urls.py`.

- CSS is already set up in `static/css/style.css`


Django Admin Features:
----------------------
- Manage news articles
- Manage categories
- Filter by date and category
- Search functionality

Next Steps:
-----------
1. Copy remaining image files to static/img/
2. Add news articles through admin panel
3. Customize templates as needed
4. Deploy to production (remember to set DEBUG=False)
