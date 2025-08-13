#!/usr/bin/env python3
"""
Twitter Sentiment Analysis - Run Script
--------------------------------------
This script runs the Flask web application for Twitter sentiment analysis.
"""

import os
from app import app
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def create_app():
    """Create and configure the Flask application."""
    # Ensure the upload folder exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    return app

if __name__ == '__main__':
    # Create the application
    app = create_app()
    
    # Get the port from environment variable or use default
    port = int(os.environ.get('PORT', 5000))
    
    # Run the application
    print(f"Starting Twitter Sentiment Analysis on http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=True)
