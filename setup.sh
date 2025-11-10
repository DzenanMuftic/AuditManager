#!/bin/bash
# Setup script for Audit Manager Flask Application

echo "==================================="
echo "Audit Manager - Setup"
echo "==================================="

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "Please edit .env file to configure your database and email settings"
fi

echo ""
echo "Setup complete!"
echo ""
echo "To start the application:"
echo "  python run.py"
echo ""
echo "Default login:"
echo "  Username: admin"
echo "  Password: admin123"
echo ""
echo "The application will be available at: http://localhost:5000"
echo ""
