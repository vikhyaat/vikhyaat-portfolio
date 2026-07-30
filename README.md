# Vikhyaat Vias — Portfolio (Django)

A single-page, self-hosted portfolio site built with Django. Dark/light
theme toggle, a 3D-tilt hero photo card, an animated data-network
background, and a Jupyter-notebook-cell motif throughout (`In [01]`,
`In [02]`...) since that's the tool you actually work in.

Everything content-related — your bio, skills, projects, certifications,
education — lives in the database and is editable from `/admin/`. You will
never need to touch HTML to add a new project.

---

## 1. Run it on your own laptop

You need Python 3.10+ installed. Then, from this folder:

```bash
# 1. Create a virtual environment (keeps this project's packages separate)
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up the database (SQLite — a single file, zero setup)
python manage.py migrate

# 4. Load your resume content (name, skills, education, certifications)
python manage.py seed_data

# 5. Create your admin login
python manage.py createsuperuser

# 6. Run the site
python manage.py runserver
```

Open **http://127.0.0.1:8000/** — that's your site.
Open **http://127.0.0.1:8000/admin/** — that's where you edit everything.

---

## 2. Add your photo and projects (no code)

1. Go to `/admin/` and log in with the superuser you created.
2. Click **Profile** → edit the one row → upload your photo under **Photo**,
   double check email/phone/location/social links → **Save**.
   (Until you upload one, the site uses the photo you already sent me,
   at `static/images/profile.png`.)
3. Click **Projects** → **Add Project**. Fill in:
   - **Title**, **short description**
   - **Description** — one bullet point per line, these become the
     "Key features" list on the card
   - **Tech stack** — comma separated, e.g. `Python, Django, PostgreSQL`
   - **GitHub URL**, **Live URL** (optional)
   - **Image** — a screenshot (optional but recommended)
4. Save. It appears on the live site immediately, no restart needed.

Do this for **FoodBridge** and any other projects whenever you're ready —
the homepage currently shows a clean "no projects yet" placeholder instead
of a lie, so it's honest until you fill it in.

---

## 3. Put it on GitHub

```bash
git init
git add .
git commit -m "Initial portfolio site"
```

Create a new repo on GitHub (github.com/vikhyaat), then:

```bash
git remote add origin https://github.com/vikhyaat/YOUR-REPO-NAME.git
git branch -M main
git push -u origin main
```

`.gitignore` already excludes your local database and secrets, so nothing
sensitive gets pushed.

---

## 4. Deploy it live — Render (free, no card required)

Render is the easiest place to host a Django app if you've never deployed
anything before: it builds straight from your GitHub repo, gives you a free
PostgreSQL database, and hands you a live `https://` URL.

**Step by step:**

1. Go to **render.com** → sign up (you can sign in with GitHub directly).
2. Click **New +** → **Blueprint**.
3. Connect your GitHub account, then pick the repo you just pushed.
   Render will detect the `render.yaml` file in this project automatically
   and configure everything — the web service, the free PostgreSQL
   database, and the environment variables — on its own.
4. Click **Apply**. Render will:
   - install everything in `requirements.txt`
   - run `python manage.py migrate` and `seed_data` (via `build.sh`)
   - start the site with `gunicorn`
5. Wait for the build to finish (2–5 minutes the first time). You'll get a
   live URL like `https://vikhyaat-portfolio.onrender.com`.
6. Create your admin login on the live site — open the **Shell** tab for
   your service in the Render dashboard and run:
   ```bash
   python manage.py createsuperuser
   ```
   Then log into `https://your-app.onrender.com/admin/` and add your photo
   and projects exactly like you did locally.

**Notes on the free tier:** Render's free web services spin down after
15 minutes of no traffic and take ~30–50 seconds to wake up on the next
visit — completely fine for a portfolio site people check occasionally.
If you ever want it always-on, Render's paid starter tier removes that.

**Custom domain (optional, later):** if you buy a domain (e.g. from
Namecheap or GoDaddy), Render's dashboard has a "Custom Domain" tab that
walks you through pointing it at your site — free of charge on Render's side.

---

## 5. Project structure

```
portfolio/
├── manage.py
├── requirements.txt
├── Procfile               # tells Render/Heroku how to run the app
├── render.yaml             # one-click Render deployment blueprint
├── build.sh                # install deps + migrate + seed, run at deploy time
├── portfolio_site/         # Django project settings/urls
├── core/                   # the app: models, admin, views
│   ├── models.py           # Profile, Skill, Project, Certification, EducationEntry
│   ├── admin.py            # admin panel configuration
│   └── management/commands/seed_data.py   # loads your resume content
├── templates/core/         # home.html, base.html
└── static/
    ├── css/style.css       # design system (dark/light tokens, 3D tilt, etc.)
    ├── js/main.js          # theme toggle, tilt tracking, canvas animation
    └── images/profile.png  # your headshot (fallback if no admin upload)
```

---

## 6. If something goes wrong

- **`ModuleNotFoundError`** locally → you forgot to `pip install -r requirements.txt`
  inside your virtual environment.
- **Static files (CSS/JS) missing after deploy** → Render runs
  `collectstatic` automatically via `build.sh`; check the Render build logs
  for errors if styling looks broken on the live URL.
- **500 error on the live site** → open the **Logs** tab on Render; the
  most common cause is a missing environment variable — `render.yaml`
  should set these automatically, but double check `SECRET_KEY` and
  `DATABASE_URL` are present under your service's **Environment** tab.
