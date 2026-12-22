"""
WSGI file for the PythonAnywhere demo.

Paste this into the WSGI configuration file linked from the Web tab, and replace
YOUR_USERNAME with your PythonAnywhere username (two places).
"""

import os
import sys
from pathlib import Path

USERNAME = "YOUR_USERNAME"
PROJECT = Path(f"/home/{USERNAME}/foodbridge")

if str(PROJECT) not in sys.path:
    sys.path.insert(0, str(PROJECT))

os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
os.environ["DJANGO_DEBUG"] = "0"
os.environ["DJANGO_ALLOWED_HOSTS"] = f"{USERNAME.lower()}.pythonanywhere.com"
os.environ["DJANGO_CSRF_TRUSTED_ORIGINS"] = f"https://{USERNAME.lower()}.pythonanywhere.com"
# Created once in the Bash console, see docs/deployment.md
os.environ["DJANGO_SECRET_KEY"] = Path(f"/home/{USERNAME}/.foodbridge_secret").read_text().strip()

from django.core.wsgi import get_wsgi_application  # noqa: E402

application = get_wsgi_application()
