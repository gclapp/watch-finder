#!/usr/bin/env python3
"""
Watch Finder - Flask Application
A standalone web app for finding and tracking vintage Rolex watches.
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import json
import os
from pathlib import Path
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', os.urandom(24))

# Get application root from environment (for reverse proxy subpath support)
APP_ROOT = os.environ.get('APP_ROOT', '')

# Template global for URL prefix
@app.context_processor
def inject_globals():
    return {'app_root': APP_ROOT}

def app_url(endpoint, **values):
    """Generate URL with APP_ROOT prefix for redirects"""
    return APP_ROOT + url_for(endpoint, **values)

# Version info
VERSION = "1.0.0"

# Watch search configuration
WATCH_SOURCES = [
    {'id': 'bobswatches', 'name': "Bob's Watches", 'url': 'https://www.bobswatches.com'},
    {'id': 'chrono24', 'name': 'Chrono24', 'url': 'https://www.chrono24.com'},
    {'id': 'ebay', 'name': 'eBay', 'url': 'https://www.ebay.com'},
    {'id': 'bezel', 'name': 'Bezel', 'url': 'https://www.getbezel.com'},
]

# Geoff's watch preferences (from USER.md)
WATCH_PREFERENCES = {
    'year': 1973,
    'model': 'Datejust',
    'case_materials': ['gold', 'two-tone'],
    'min_size_mm': 36,
    'dial_preferences': ['blue', 'black', 'champagne', 'linen', 'silver', 'white'],
    'sigma_dial_preferred': True,
}

@app.route('/')
def index():
    """Home page - redirect to search form"""
    return redirect(app_url('watch_index'))

@app.route('/watch')
def watch_index():
    """Watch Finder - Search Form"""
    return render_template('watch_search.html', 
                         version=VERSION,
                         sources=WATCH_SOURCES,
                         preferences=WATCH_PREFERENCES)

@app.route('/watch/search', methods=['POST'])
def watch_search():
    """Handle watch search form submission"""
    source = request.form.get('source', '')
    model = request.form.get('model', 'Datejust')
    year = request.form.get('year', '1973')
    case_material = request.form.get('case_material', '')
    dial_color = request.form.get('dial_color', '')
    
    if not source:
        flash('Please select a source', 'error')
        return redirect(app_url('watch_index'))
    
    # Store search params in session
    session['watch_search_params'] = {
        'source': source,
        'model': model,
        'year': year,
        'case_material': case_material,
        'dial_color': dial_color,
        'searched_at': datetime.now().isoformat()
    }
    
    flash(f'Searching {source} for {year} {model}...', 'info')
    return redirect(app_url('watch_results'))

@app.route('/watch/results')
def watch_results():
    """Display watch search results"""
    search_params = session.get('watch_search_params', {})
    
    # Placeholder for results - would be populated by scraper
    watches = session.get('watch_results', [])
    
    return render_template('watch_results.html',
                         watches=watches,
                         search_params=search_params,
                         count=len(watches),
                         version=VERSION)

@app.route('/preferences')
def preferences():
    """Display watch preferences"""
    return render_template('preferences.html',
                         preferences=WATCH_PREFERENCES,
                         version=VERSION)

@app.route('/api/search', methods=['POST'])
def api_search():
    """API endpoint for watch search"""
    data = request.get_json()
    source = data.get('source')
    model = data.get('model', 'Datejust')
    year = data.get('year', '1973')
    
    if not source:
        return jsonify({'error': 'Source is required'}), 400
    
    # Placeholder - would integrate with actual scrapers
    return jsonify({
        'success': True,
        'source': source,
        'model': model,
        'year': year,
        'message': 'Search initiated',
        'results': []
    })

@app.route('/api/preferences')
def api_preferences():
    """API endpoint for watch preferences"""
    return jsonify({
        'success': True,
        'preferences': WATCH_PREFERENCES
    })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'version': VERSION,
        'service': 'watch-finder'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
