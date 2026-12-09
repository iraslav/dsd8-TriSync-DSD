#!/usr/bin/env python3
"""Backward-compatible entrypoint: python run_dashboard.py [--port 8080 --no-browser]."""
from dashboard.server import main

if __name__=='__main__':main()
