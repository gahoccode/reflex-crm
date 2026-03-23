# Reflex Assets

This directory contains templates and configuration files for Reflex applications.

## Files

### rxconfig.py
Default Reflex configuration file template. Copy this to your project root and customize:
- `app_name`: Your application name
- `frontend_port`: Frontend development server port (default: 3000)
- `backend_port`: Backend API server port (default: 8000)
- Other configuration options

### .env.example
Environment variables template. Copy to `.env` and update with your values:
- App configuration
- Database URLs
- API keys
- Deployment settings

### Dockerfile.railway
Multi-stage Dockerfile template for deploying Reflex apps to Railway. Features:
- **Stage 1 (builder)**: Installs dependencies, builds frontend with `reflex export`
- **Stage 2 (caddy)**: Prepares Caddy web server configuration
- **Stage 3 (final)**: Combines backend (Reflex) and frontend (Caddy) using GNU parallel
- Static frontend served by Caddy, dynamic backend served by Reflex

### Caddyfile.railway
Caddy web server configuration for Railway deployment:
- Serves static frontend files from `.web/public`
- Proxies `/api/*` requests to Reflex backend on port 8000
- Handles WebSocket connections for `/_event/*` routes
- SPA routing fallback to index.html
- Built-in health check endpoint

### Dockerfile.render
Multi-stage Dockerfile template for deploying Reflex apps to Render. Features:
- **Stage 1 (builder)**: Installs dependencies, builds frontend with `reflex export`
- **Stage 2 (final)**: Combines backend (Reflex) and frontend (Caddy) using shell background process
- Uses Render's default port 10000 (configurable via PORT env var)
- Installs Caddy directly with apt-get (lighter than multi-stage)
- Static frontend served by Caddy, dynamic backend served by Reflex

### Caddyfile.render
Caddy web server configuration for Render deployment:
- Uses Render's PORT environment variable (defaults to 10000)
- Serves static frontend files from `.web/public`
- Proxies `/api/*` requests to Reflex backend on port 8000
- Handles WebSocket connections for `/_event/*` routes
- SPA routing fallback to index.html
- Health check endpoint at `/health`

## Usage

### Basic Setup
1. Copy `rxconfig.py` to your project root
2. Copy `.env.example` to `.env` and update values
3. Customize configuration for your application

### Railway Deployment
1. Copy `Dockerfile.railway` to `Dockerfile` in your project root
2. Copy `Caddyfile.railway` to `Caddyfile` in your project root
3. Ensure `requirements.txt` includes all dependencies
4. Deploy to Railway (Railway automatically detects Dockerfile)

**Note**: Railway automatically sets `RAILWAY_PUBLIC_DOMAIN` environment variable.

### Render Deployment
1. Copy `Dockerfile.render` to `Dockerfile` in your project root
2. Copy `Caddyfile.render` to `Caddyfile` in your project root
3. Ensure `requirements.txt` includes all dependencies
4. Deploy to Render (Render automatically detects Dockerfile)

**Note**: Render uses port 10000 by default. The PORT env var is automatically set by Render.

## Configuration Precedence

Reflex configuration is applied in this order (highest to lowest):
1. Command line arguments: `reflex run --frontend-port 3001`
2. Environment variables: `export FRONTEND_PORT=3001`
3. rxconfig.py file: `config = rx.Config(frontend_port=3000)`
