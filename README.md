# Watch Finder

A standalone web application for finding and tracking vintage Rolex watches, specifically designed for hunting 1973 Datejust models.

![Watch Finder Logo](static/logo.png)

## Features

- **Multi-Source Search**: Search across Bob's Watches, Chrono24, eBay, and Bezel
- **Preference Tracking**: Configure and save watch preferences
- **1973 Datejust Focus**: Optimized for finding Geoff's birth year watches
- **Web Interface**: Clean, responsive UI for searching and viewing results
- **API Endpoint**: JSON API for programmatic access

## Watch Preferences

The app is configured to search for:
- **Year**: 1973 (birth year)
- **Model**: Rolex Datejust
- **Case**: Gold or two-tone, 36mm or larger
- **Dial Colors**: Blue and black (favorites) > Champagne/linen > Silver/white
- **Special**: Sigma dial preferred (not required)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Development
```bash
python app.py
```

### Production
```bash
gunicorn -c gunicorn.conf.py app:app
```

## API

### Search Watches
```bash
POST /api/search
Content-Type: application/json

{
  "source": "bobswatches",
  "model": "Datejust",
  "year": "1973"
}
```

### Get Preferences
```bash
GET /api/preferences
```

## Data Sources

- **Bob's Watches**: Trusted vintage Rolex dealer
- **Chrono24**: Global watch marketplace
- **eBay**: Auction and buy-it-now listings
- **Bezel**: Modern watch trading platform

## Project Structure

```
watch-finder/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── static/
│   └── logo.png       # Watch Finder logo
└── templates/         # HTML templates (to be added)
```

## Logo

The Watch Finder logo features a Rolex DateJust style watch with lobster claws as the hour and minute hands, and a friendly lobster character in the center of the watch face - a playful nod to the "Claw" in OpenClaw.

## License

Private - For internal use only
