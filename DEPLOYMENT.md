# Watch Finder Deployment

## Status: ✅ Partially Deployed

The Watch Finder application is deployed and accessible at:
- **Current URL:** https://nyceats.openclapp.com/watchfinder/
- **Health Check:** https://nyceats.openclapp.com/watchfinder/health

## What's Working

1. ✅ Flask application running on port 5001
2. ✅ Systemd service configured (`watch-finder.service`)
3. ✅ Nginx reverse proxy configured
4. ✅ HTTPS working (via nyceats.openclapp.com certificate)
5. ✅ Health endpoint responding correctly
6. ✅ All templates with proper styling
7. ✅ Search form and preferences pages

## To Complete Full Deployment

To make the app available at **https://watchfinder.openclapp.com**, you need to:

### Step 1: Add DNS Record

Add an A record for `watchfinder.openclapp.com` pointing to the server IP:
- **Type:** A
- **Name:** watchfinder
- **Value:** 16.59.79.163
- **TTL:** 300 (or Auto)

Where to add this depends on your DNS provider:
- If using AWS Route 53: Add to the openclapp.com hosted zone
- If using another provider: Add to your DNS management console

### Step 2: Run SSL Certificate Command

Once DNS is propagated (may take 5-30 minutes), run:

```bash
sudo certbot certonly --nginx -d watchfinder.openclapp.com --non-interactive --agree-tos -m geoff.clapp@gmail.com
```

### Step 3: Update Nginx Configuration

Replace the temporary configuration with the final one:

```bash
sudo cp /tmp/watch-finder-final.conf /etc/nginx/sites-available/watch-finder
sudo ln -sf /etc/nginx/sites-available/watch-finder /etc/nginx/sites-enabled/watch-finder
sudo nginx -t && sudo systemctl reload nginx
```

### Step 4: Update App Configuration

Remove the APP_ROOT environment variable since we'll be using the root path:

```bash
sudo sed -i '/Environment="APP_ROOT=\/watchfinder"/d' /etc/systemd/system/watch-finder.service
sudo systemctl daemon-reload
sudo systemctl restart watch-finder
```

### Step 5: Remove Path-Based Routing (Optional)

If you want to remove the `/watchfinder/` path from nyceats.openclapp.com:

```bash
sudo sed -i '/# Watch Finder app/,/# Health check.*no auth/{/# Health check.*no auth/!d}' /etc/nginx/sites-available/resy-system
sudo nginx -t && sudo systemctl reload nginx
```

## Verification

After completing the steps above, verify:

```bash
# Test health endpoint
curl https://watchfinder.openclapp.com/health

# Should return:
# {"service": "watch-finder", "status": "healthy", "version": "1.0.0"}
```

## Files and Locations

- **Application:** `/home/ubuntu/.openclaw/workspace/watch-finder/`
- **Service:** `/etc/systemd/system/watch-finder.service`
- **Nginx Config:** `/etc/nginx/sites-available/watch-finder`
- **Logs:** `sudo journalctl -u watch-finder -f`

## Current Architecture

```
User → HTTPS → nginx (nyceats.openclapp.com) → /watchfinder/ → Flask (port 5001)
```

## Target Architecture (after DNS setup)

```
User → HTTPS → nginx (watchfinder.openclapp.com) → Flask (port 5001)
```

## Notes

- The app is currently configured with `APP_ROOT=/watchfinder` for path-based routing
- Once DNS is set up, this can be removed for cleaner URLs
- The systemd service auto-starts on boot
- Nginx handles SSL termination and static file serving