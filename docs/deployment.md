# Live demo on PythonAnywhere

The demo runs on PythonAnywhere's free plan, which needs no payment card. GitHub
Pages can't run Django (it only serves static files), and Render asks for a card
even on its free plan, so PythonAnywhere hosts the app and the README links to it.

## What to expect

- Address: `https://<username>.pythonanywhere.com`
- Free web apps switch off if nobody clicks **Run until 1 month from today** on
  the Web tab for a month. Click it the week before the demo.
- The SQLite database stays between visits. To reset to clean demo data, see
  "Resetting the demo" below.
- Updates are manual: pull the latest `main` and reload (see below).

## Demo logins

All demo accounts use the password `foodbridge-demo`.

| Account                  | Role      |
|--------------------------|-----------|
| `kirkstall@demo.test`    | Donor     |
| `freshmart@demo.test`    | Donor     |
| `stannes@demo.test`      | Charity   |
| `hopekitchen@demo.test`  | Charity   |
| `admin@demo.test`        | Admin     |

## First-time setup

1. Create a free "Beginner" account at pythonanywhere.com.
2. The repo is private, so make a read-only GitHub token: GitHub → Settings →
   Developer settings → Fine-grained tokens → Generate new token. Repository
   access: only `foodbridge`. Permissions: Contents, read-only.
3. On PythonAnywhere open **Consoles → Bash** and run, putting your token in:

   ```bash
   git clone https://TOKEN@github.com/Lvadimm/foodbridge.git
   cd foodbridge
   git remote set-url origin https://github.com/Lvadimm/foodbridge.git
   mkvirtualenv --python=python3.13 foodbridge
   pip install -r requirements.txt
   python -c "import secrets; print(secrets.token_urlsafe(50))" > ~/.foodbridge_secret
   python manage.py migrate
   python manage.py collectstatic --no-input
   python manage.py load_demo_data
   ```

   The `set-url` line removes the token from the saved remote.
4. **Web → Add a new web app → Next → Manual configuration → Python 3.13.**
5. On the Web tab set:
   - Source code: `/home/<username>/foodbridge`
   - Virtualenv: `/home/<username>/.virtualenvs/foodbridge`
   - Static files: URL `/static/`, directory `/home/<username>/foodbridge/staticfiles`
6. Open the WSGI configuration file link, delete everything in it, paste the
   contents of `deploy/pythonanywhere_wsgi.py`, put your username in
   `USERNAME = "..."` and save.
7. Click **Reload**. The site is live at `https://<username>.pythonanywhere.com`.

## Updating after a new release

```bash
cd ~/foodbridge
git pull https://TOKEN@github.com/Lvadimm/foodbridge.git main
workon foodbridge
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --no-input
```

Then click **Reload** on the Web tab.

## Resetting the demo

```bash
cd ~/foodbridge && workon foodbridge
rm db.sqlite3
python manage.py migrate
python manage.py load_demo_data
```

Then **Reload**.
