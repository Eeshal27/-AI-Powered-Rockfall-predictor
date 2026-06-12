""
WSGI config for Rockfall Risk Prediction System.

This module contains the WSGI application used by the production server.
It exposes a module-level variable named ``application``. 

For more information on this file, see
https://docs.djangoproject.com/en/3.2/howto/deployment/wsgi/
"""
import os
import sys
from pathlib import Path

# Add the project directory to the Python path
project_root = Path(__file__).parent.absolute()
sys.path.insert(0, str(project_root))

# Set the default Django settings module
os.environ.setdefault('FLASK_APP', 'app:create_app')
os.environ.setdefault('FLASK_ENV', 'production')

# Import the application
from app import create_app

# Create the application
application = create_app()

if __name__ == "__main__":
    # This is only used when running the application directly
    # In production, this file is used by Gunicorn or another WSGI server
    application.run(host='0.0.0.0', port=5000)
