# Streamlit YouTube Downloader

This is a Streamlit version of the YouTube Downloader application that can be deployed to Streamlit Community Cloud for **FREE** with a public URL.

## 🚀 Quick Deploy to Streamlit Cloud (Get Your Link!)

### Prerequisites
- A GitHub account
- This repository forked to your account OR merge this PR to main branch

### Steps to Deploy:

1. **Go to Streamlit Cloud**: https://share.streamlit.io/

2. **Sign in with GitHub**

3. **Click "New app"**

4. **Fill in the details:**
   - **Repository**: `sirramcharan/youtubedownloader`
   - **Branch**: `main` (or your default branch)
   - **Main file path**: `streamlit_app.py`

5. **Click "Deploy!"**

6. **Wait 2-3 minutes** for the app to build and deploy

7. **🎉 You'll get a public URL like:**
   ```
   https://youtubedownloader.streamlit.app
   ```
   or
   ```
   https://sirramcharan-youtubedownloader-streamlit-app-xxxxx.streamlit.app
   ```

8. **Access it from anywhere!** Bookmark it, share it, add it to your phone's home screen!

## 📱 Features

- **🎬 MP4 Video Downloads** - Multiple quality options (Best, 1080p, 720p, 480p, 360p)
- **🎵 MP3 Audio Downloads** - High-quality 192kbps audio extraction
- **💻 Beautiful UI** - Purple gradient design with responsive layout
- **🚀 Fast Processing** - Powered by yt-dlp and FFmpeg
- **🔒 Secure** - No data storage, files processed in memory
- **📱 Mobile Friendly** - Works great on phones and tablets

## 🎯 How to Use

1. Paste a YouTube URL
2. Select format (MP4 or MP3)
3. Choose quality (for MP4)
4. Click "Download Now"
5. Wait for processing
6. Click the download button to save your file

## 🛠️ Local Development

To run locally:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run streamlit_app.py
```

The app will open in your browser at `http://localhost:8501`

## 📦 Files

- `streamlit_app.py` - Main Streamlit application
- `.streamlit/config.toml` - Streamlit configuration (theme colors)
- `packages.txt` - System dependencies (ffmpeg)
- `requirements.txt` - Python dependencies

## ⚠️ Important Notes

**Streamlit Cloud Free Tier:**
- Apps can sleep after inactivity (wake up in ~10 seconds)
- Limited to 1GB memory
- Limited to 1 CPU core
- Perfect for personal use!

**Legal:**
- Only download content you have permission to download
- Respect YouTube's Terms of Service
- This is for personal/educational use only

## 🔧 Troubleshooting

**App not deploying?**
- Make sure all files are committed to your repository
- Check that `streamlit_app.py` is in the root directory
- Verify `packages.txt` exists for FFmpeg dependency

**Downloads failing?**
- Some videos may be region-locked or age-restricted
- Try a different quality setting
- Check that the URL is a valid YouTube link

**App is slow?**
- First load after sleep takes ~10-20 seconds
- Large videos take longer to process
- Free tier has limited resources

## 📚 Related Files

This repository also includes a Flask version (`app.py`) which can be deployed to:
- Render
- Railway
- Fly.io
- Heroku
- Docker

See `DEPLOYMENT.md` for Flask deployment instructions.

## 🙏 Credits

- Built with [Streamlit](https://streamlit.io/)
- Powered by [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- Video processing with [FFmpeg](https://ffmpeg.org/)

---

**Made with ❤️ for easy YouTube downloads**
