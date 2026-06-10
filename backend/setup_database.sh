#!/bin/bash

# Database Migration Script for Healthcare ETL Platform
# This script sets up the database and creates all necessary migrations

echo "================================================"
echo "Healthcare ETL Platform - Database Setup"
echo "================================================"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if manage.py exists
if [ ! -f "manage.py" ]; then
    echo -e "${RED}Error: manage.py not found. Run this script from the backend directory.${NC}"
    exit 1
fi

echo -e "${YELLOW}Step 1: Making migrations...${NC}"
python manage.py makemigrations authentication
python manage.py makemigrations patients
python manage.py makemigrations etl
python manage.py makemigrations analytics
python manage.py makemigrations ml
python manage.py makemigrations dashboard
python manage.py makemigrations reports

echo -e "${YELLOW}Step 2: Applying migrations...${NC}"
python manage.py migrate

echo -e "${YELLOW}Step 3: Creating superuser...${NC}"
echo -e "${YELLOW}Note: You can also create a superuser later with:${NC}"
echo "python manage.py createsuperuser"

read -p "Do you want to create a superuser now? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    python manage.py createsuperuser
fi

echo -e "${YELLOW}Step 4: Collecting static files...${NC}"
python manage.py collectstatic --noinput

echo -e "${GREEN}✓ Database setup completed successfully!${NC}"
echo ""
echo -e "${YELLOW}Next steps:${NC}"
echo "1. Run the development server:"
echo "   python manage.py runserver"
echo ""
echo "2. Access the application:"
echo "   - Admin: http://localhost:8000/admin/"
echo "   - API Docs: http://localhost:8000/api/docs/"
echo ""
echo "3. Create test data:"
echo "   - Use the ETL endpoint: POST /api/etl/run/"
echo ""
