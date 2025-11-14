# YouTube Downloader - Deployment Guide

This guide will help you deploy the YouTube Downloader application to various cloud platforms.

## Quick Deploy Links

### Deploy to Render
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

### Deploy to Railway
[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/new/template)

## Option 1: Deploy to Render (Recommended)

Render is a free and easy platform to deploy web applications.

### Steps:

1. **Fork this repository** to your GitHub account

2. **Sign up for Render** at https://render.com (it's free!)

3. **Create a New Web Service:**
   - Click "New +" → "Web Service"
   - Connect your GitHub account
   - Select the `youtubedownloader` repository
   - Configure the service:
     - **Name**: youtube-downloader (or any name you prefer)
     - **Region**: Choose closest to you
     - **Branch**: main (or your default branch)
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `python app.py`
     - **Instance Type**: Free

4. **Add Build Pack:**
   - In the "Environment" section, add:
   ```
   PYTHON_VERSION=3.11.0
   ```

5. **Click "Create Web Service"**

6. Wait for the build to complete (usually 2-3 minutes)

7. **Your app will be live!** Render will give you a URL like:
   ```
   https://youtube-downloader-xxxx.onrender.com
   ```

### Important Notes for Render:
- Free tier services may spin down after 15 minutes of inactivity
- First request after inactivity may take 30-60 seconds
- FFmpeg is pre-installed on Render's Python environment

## Option 2: Deploy to Railway

Railway offers a simple deployment with automatic HTTPS.

### Steps:

1. **Fork this repository**

2. **Sign up for Railway** at https://railway.app

3. **Create New Project:**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your forked `youtubedownloader` repository

4. **Railway will automatically:**
   - Detect it's a Python app
   - Install dependencies from `requirements.txt`
   - Start the app using the `Procfile`
   - Install FFmpeg automatically

5. **Generate Domain:**
   - Go to your service settings
   - Click "Generate Domain"
   - Your app will be available at: `https://your-app.railway.app`

### Railway Notes:
- Free tier includes $5 credit per month
- Automatic HTTPS and custom domains
- Very fast cold starts

## Option 3: Deploy to Fly.io

Fly.io offers edge deployment with global distribution.

### Steps:

1. **Install Fly CLI:**
   ```bash
   curl -L https://fly.io/install.sh | sh
   ```

2. **Sign up/Login:**
   ```bash
   fly auth signup
   # or
   fly auth login
   ```

3. **Launch the app:**
   ```bash
   cd youtubedownloader
   fly launch
   ```
   - Choose app name
   - Select region
   - Don't deploy yet (we need to configure)

4. **Your `fly.toml` should look like this:**
   ```toml
   app = "your-app-name"
   primary_region = "iad"

   [build]

   [http_service]
     internal_port = 5000
     force_https = true
     auto_stop_machines = true
     auto_start_machines = true
     min_machines_running = 0

   [[vm]]
     memory = '1gb'
     cpu_kind = 'shared'
     cpus = 1
   ```

5. **Deploy:**
   ```bash
   fly deploy
   ```

6. **Your app will be at:** `https://your-app-name.fly.dev`

## Option 4: Deploy to Heroku

Heroku is a classic platform with easy deployment.

### Steps:

1. **Install Heroku CLI:**
   ```bash
   curl https://cli-assets.heroku.com/install.sh | sh
   ```

2. **Login:**
   ```bash
   heroku login
   ```

3. **Create app:**
   ```bash
   cd youtubedownloader
   heroku create your-app-name
   ```

4. **Add FFmpeg buildpack:**
   ```bash
   heroku buildpacks:add --index 1 https://github.com/jonathanong/heroku-buildpack-ffmpeg-latest.git
   heroku buildpacks:add --index 2 heroku/python
   ```

5. **Deploy:**
   ```bash
   git push heroku main
   ```

6. **Open app:**
   ```bash
   heroku open
   ```

### Heroku Notes:
- Free tier was discontinued; requires paid plan
- Includes 512MB-1GB RAM depending on dyno type

## Option 5: Deploy with Docker (Self-Hosted)

If you have your own server, you can deploy using Docker.

### Steps:

1. **Install Docker** on your server

2. **Clone the repository:**
   ```bash
   git clone https://github.com/sirramcharan/youtubedownloader.git
   cd youtubedownloader
   ```

3. **Build the Docker image:**
   ```bash
   docker build -t youtube-downloader .
   ```

4. **Run the container:**
   ```bash
   docker run -d -p 5000:5000 --name youtube-downloader youtube-downloader
   ```

5. **Access at:** `http://your-server-ip:5000`

### Using Docker Compose:

Create `docker-compose.yml`:
```yaml
version: '3.8'
services:
  web:
    build: .
    ports:
      - "5000:5000"
    restart: unless-stopped
    environment:
      - PORT=5000
```

Run:
```bash
docker-compose up -d
```

## Option 6: Deploy to Vercel (Serverless)

**Note:** Vercel is primarily for static sites and serverless functions. For this Flask app, you'll need to adapt it to use Vercel's serverless function format, which is more complex. We recommend using Render or Railway instead.

## Environment Variables

For all platforms, you can optionally set:

- `PORT`: The port to run on (default: 5000)

## Post-Deployment

After deploying, you can:

1. **Share your link** with anyone - they can download YouTube videos!
2. **Bookmark it** on your devices for easy access
3. **Add it to your home screen** on mobile devices

## Monitoring and Logs

### Render:
```bash
# View logs
render logs -s your-service-name
```

### Railway:
- View logs in the Railway dashboard
- Real-time log streaming available

### Fly.io:
```bash
# View logs
fly logs
```

### Heroku:
```bash
# View logs
heroku logs --tail
```

## Troubleshooting

### "Download failed" errors:
- Check that FFmpeg is installed (should be automatic on Render/Railway)
- Verify the YouTube URL is valid
- Some videos may be region-locked or age-restricted

### Slow cold starts:
- Free tier services sleep after inactivity
- First request may take 30-60 seconds
- Consider paid tier for always-on service

### Out of memory errors:
- Increase memory allocation in platform settings
- Large videos (>1GB) may require more memory

## Cost Comparison

| Platform | Free Tier | Notes |
|----------|-----------|-------|
| Render | ✅ Yes | 750 hours/month, may sleep |
| Railway | ✅ $5 credit | ~20-30 hours with credit |
| Fly.io | ✅ Limited | 3 shared-cpu-1x VMs |
| Heroku | ❌ No | Requires paid plan ($7+/month) |

## Recommendations

- **For personal use (free):** Render or Railway
- **For production:** Railway (best performance) or Fly.io (edge deployment)
- **For learning:** Render (easiest to get started)

## Security Notes

- This app doesn't store user data
- Downloaded files are automatically deleted after 1 hour
- Always respect copyright and YouTube's Terms of Service
- Only download content you have permission to download

## Need Help?

- Check the main README.md for more information
- Open an issue on GitHub if you encounter problems
- Make sure all dependencies are installed correctly

---

Happy downloading! 🎥🎵
