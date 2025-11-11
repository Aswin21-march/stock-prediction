#!/usr/bin/env python3
"""
Production-ready entry point for the Stock Prediction Platform
"""

import os
from app import app, init_db

if __name__ == '__main__':
    # Initialize database
    init_db()
    
    # Get configuration from environment
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    print("Starting Stock Prediction Platform...")
    print(f"Server running on port {port}")
    print(f"Debug mode: {debug}")
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )