#!/usr/bin/env python3
"""
Audit Manager - Flask Application Entry Point
"""
import os
from app import create_app

app = create_app(os.getenv('FLASK_ENV', 'development'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
