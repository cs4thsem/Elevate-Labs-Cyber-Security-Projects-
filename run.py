#!/usr/bin/env python3
"""
WAVS - Web Application Vulnerability Scanner
Entry point for running the Flask application
"""

from wavs.app.ui.app import create_app
import os

if __name__ == '__main__':
  app = create_app()
  
  # Get configuration from environment
  debug = os.environ.get('FLASK_ENV') == 'development'
  port = int(os.environ.get('PORT', 5000))
  host = os.environ.get('HOST', '127.0.0.1')
  
  print("=" * 60)
  print("WAVS - Web Application Vulnerability Scanner")
  print("=" * 60)
  print(f"Starting server on http://{host}:{port}")
  print("\nLEGAL NOTICE:")
  print("This tool is for authorized testing only.")
  print("Do not scan systems you do not own or have")
  print("explicit written permission to test.")
  print("=" * 60)
  
  app.run(host=host, port=port, debug=debug)
