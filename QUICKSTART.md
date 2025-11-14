# 🚀 Quick Start - Get Your YouTube Downloader Online in 5 Minutes!

The fastest way to get your YouTube downloader up and running.

## ⚡ Option 1: Deploy to Render (Easiest - 100% Free)

This is the **recommended** option for beginners. Takes about 3 minutes.

### Steps:

1. **Click this button:** [![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/sirramcharan/youtubedownloader)

2. **Sign up for Render** (if you don't have an account)
   - Use your GitHub account to sign up (fastest)

3. **Fill in the details:**
   - **Name:** `youtube-downloader` (or choose your own)
   - **Branch:** Leave as default
   - Click **"Apply"**

4. **Wait 2-3 minutes** for the build to complete

5. **🎉 Done!** Your app is live at: `https://youtube-downloader-xxxx.onrender.com`

### 📱 Save it:
- Bookmark the URL in your browser
- Add to your phone's home screen
- Share with friends!

---

## ⚡ Option 2: Deploy to Railway (Also Easy & Free)

Takes about 3 minutes.

### Steps:

1. **Go to Railway:** https://railway.app/new

2. **Sign in with GitHub**

3. **Click "Deploy from GitHub repo"**

4. **Select this repository:** `sirramcharan/youtubedownloader`

5. **Railway automatically:**
   - Detects it's a Python app
   - Installs all dependencies
   - Starts your app
   - Gives you a URL

6. **Generate a domain:**
   - Click on your service
   - Go to "Settings"
   - Click "Generate Domain"

7. **🎉 Your app is live!** at `https://your-app.railway.app`

---

## 💻 Option 3: Run Locally (For Testing)

Want to test it on your computer first?

### For Windows:

1. **Install Python** from https://python.org (version 3.8+)
2. **Install FFmpeg** from https://ffmpeg.org/download.html
3. **Open Command Prompt and run:**
   ```cmd
   git clone https://github.com/sirramcharan/youtubedownloader.git
   cd youtubedownloader
   pip install -r requirements.txt
   python app.py
   ```
4. **Open browser:** http://localhost:5000

### For Mac:

1. **Open Terminal and run:**
   ```bash
   # Install Homebrew if you don't have it
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   
   # Install dependencies
   brew install python ffmpeg
   
   # Clone and run
   git clone https://github.com/sirramcharan/youtubedownloader.git
   cd youtubedownloader
   pip3 install -r requirements.txt
   python3 app.py
   ```
2. **Open browser:** http://localhost:5000

### For Linux:

1. **Open Terminal and run:**
   ```bash
   # Install dependencies
   sudo apt-get update
   sudo apt-get install python3 python3-pip ffmpeg
   
   # Clone and run
   git clone https://github.com/sirramcharan/youtubedownloader.git
   cd youtubedownloader
   pip3 install -r requirements.txt
   python3 app.py
   ```
2. **Open browser:** http://localhost:5000

---

## 🎯 How to Use

Once your app is running:

1. **Paste a YouTube URL** into the text box
2. **Choose format:**
   - 🎬 **MP4** - Download the full video
   - 🎵 **MP3** - Extract just the audio
3. **Select quality** (for MP4):
   - Best Quality (recommended)
   - 1080p
   - 720p
   - 480p
   - 360p
4. **Click "Download Now"**
5. **Wait a few seconds** - the file will download automatically!

---

## 📱 Add to Your Phone

### iPhone (iOS):

1. Open your app in Safari
2. Tap the **Share** button
3. Scroll down and tap **"Add to Home Screen"**
4. Name it "YouTube DL" or whatever you like
5. Tap **Add**

Now it's like a native app on your phone! 📲

### Android:

1. Open your app in Chrome
2. Tap the **⋮** menu
3. Tap **"Add to Home screen"**
4. Name it and tap **Add**

---

## ⚠️ Important Notes

- **Free tier limitations:** 
  - Render: App may sleep after 15 min of inactivity (wakes up in ~30 seconds)
  - Railway: $5 free credit per month
  
- **Legal:** Only download videos you have permission to download

- **File storage:** Downloaded files are automatically deleted after 1 hour

---

## 🔧 Troubleshooting

### App not working after deployment?

1. **Check the logs** in your hosting platform dashboard
2. **Wait a few minutes** - first build can take time
3. **Try a different platform** if one doesn't work

### Download fails?

1. **Check the URL** - make sure it's a valid YouTube link
2. **Try a different quality** - some aren't available for all videos
3. **Check video availability** - region-locked videos won't work

### App is slow?

1. **First request after sleep** takes ~30-60 seconds on free tier
2. **Large videos** take longer to process
3. **Consider upgrading** to paid tier for faster performance

---

## 🎉 You're Done!

You now have your own YouTube downloader that you can access from anywhere!

### What's Next?

- **Share the link** with friends and family
- **Bookmark it** for easy access
- **Check out the API** if you want to integrate it into other projects (see API.md)
- **Star the repository** on GitHub if you find it useful! ⭐

---

## 📚 Need More Help?

- **Full README:** [README.md](README.md)
- **Deployment Guide:** [DEPLOYMENT.md](DEPLOYMENT.md)
- **API Documentation:** [API.md](API.md)
- **Issues?** Open an issue on GitHub

---

**Enjoy your YouTube downloader!** 🎥🎵

Made with ❤️ for easy video downloads
