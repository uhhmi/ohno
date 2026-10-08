
# --- Apply migrations ---
echo "📦 Applying database migrations . . ."
python manage.py migrate --noinput

# --- Collect static files ---
echo "🗂️ Collecting static files"
python manage.py collectstatic --noinput

# --- Run Django system checks ---
echo "🔍 Running system checks . . ."
python manage.py check --deploy

# --- Superuser Creation (only if not exists) ---
echo "👤 Ensuring superuser exists"
python manage.py shell <<EOF
from django.contrib.auth import get_user_model
import os

User = get_user_model()
email = os.getenv("DJANGO_SUPERUSER_EMAIL")
password = os.getenv("DJANGO_SUPERUSER_PASSWORD")

if email and password:
    if not User.objects.filter(email=email).exists():
        User.objects.create_superuser(email=email, password=password)
        print("✅ Superuser created")
    else:
        print("ℹ️ Superuser already exists")
else:
    print("⚠️ Missing superuser env vars")
EOF