"""
Gunicorn configuration for Watch Finder
"""

import multiprocessing
import os

# Server socket
bind = "0.0.0.0:5001"
backlog = 2048

# Worker processes
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = "sync"
worker_connections = 1000
timeout = 120
keepalive = 5

# Logging
accesslog = "-"
errorlog = "-"
loglevel = "info"

# Process naming
proc_name = "watch-finder"

# Server mechanics
daemon = False
pidfile = "/tmp/watch-finder.pid"

# SSL (handled by nginx)
forwarded_allow_ips = "*"
secure_scheme_headers = {
    'X-FORWARDED-PROTOCOL': 'ssl',
    'X-FORWARDED-PROTO': 'https',
    'X-FORWARDED-SSL': 'on'
}

# Environment
raw_env = [
    "FLASK_ENV=production",
]

# Preload app for memory efficiency
preload_app = True