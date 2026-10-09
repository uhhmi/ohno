
# --- Apply migrations ---
echo "📦 Applying database migrations . . ."
python manage.py migrate --noinput

python manage.py shell -c "
from django.db import connection
print('Database host:', connection.settings_dict['HOST'])
print('Database name:', connection.settings_dict['NAME'])
with connection.cursor() as cursor:
    cursor.execute('SELECT current_database(), current_user')
    print('Connected to:', cursor.fetchone())
"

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
user = os.getenv("DJANGO_SUPERUSER")
password = os.getenv("DJANGO_SUPERUSER_PASSWORD")
email = os.getenv("DJANGO_SUPERUSER_EMAIL")

if user and password:
    if not User.objects.filter(username=user).exists():
        User.objects.create_superuser(username=user, email=email, password=password)
        print("✅ Superuser created")
    else:
        print("ℹ️ Superuser already exists")
else:
    print("⚠️ Missing superuser env vars")
EOF