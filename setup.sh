#!/bin/bash
# Wagtail Backend Setup Script
# Voert alle benodigde stappen uit om de Wagtail backend op te starten

set -e

echo "🚀 Wagtail Backend Setup"
echo "========================"
echo ""

# Check of .env bestaat
if [ ! -f .env ]; then
    echo "📝 .env bestand niet gevonden, maak .env.example aan..."
    if [ -f .env.example ]; then
        cp .env.example .env
        echo "✅ .env bestand aangemaakt van .env.example"
        echo "⚠️  Pas .env aan indien nodig!"
    else
        echo "❌ .env.example niet gevonden!"
        exit 1
    fi
fi

# Start Docker containers
echo ""
echo "🐳 Start Docker containers..."
docker-compose up -d

# Wacht tot PostgreSQL klaar is
echo ""
echo "⏳ Wacht tot PostgreSQL klaar is..."
sleep 5

# Run migrations
echo ""
echo "📦 Run database migrations..."
docker-compose exec -T wagtail python manage.py migrate

# Collect static files
echo ""
echo "📁 Collect static files..."
docker-compose exec -T wagtail python manage.py collectstatic --noinput

# Check of superuser bestaat
echo ""
echo "👤 Check of superuser bestaat..."
SUPERUSER_EXISTS=$(docker-compose exec -T wagtail python manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); print('True' if User.objects.filter(is_superuser=True).exists() else 'False')" 2>/dev/null | tail -1)

if [ "$SUPERUSER_EXISTS" != "True" ]; then
    echo ""
    echo "⚠️  Geen superuser gevonden!"
    echo "   Maak een superuser aan met:"
    echo "   docker-compose exec wagtail python manage.py createsuperuser"
else
    echo "✅ Superuser bestaat al"
fi

echo ""
echo "✅ Setup voltooid!"
echo ""
echo "🌐 Wagtail admin: http://localhost:8000/admin"
echo "📡 REST API: http://localhost:8000/api/"
echo ""
echo "📝 Volgende stappen:"
echo "   1. Maak een Site aan in Django admin (Sites > Sites)"
echo "   2. Maak een HomePage aan voor elke Site"
echo "   3. Configureer SiteSettings voor elke Site"
echo ""

