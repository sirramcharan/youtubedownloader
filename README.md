# YouTube Downloader 🎥

A simple and elegant web application to download YouTube videos in MP3 or MP4 format with quality options.

**Available in 2 versions:**
- **Streamlit** - Easy cloud deployment with public URL (recommended for quick start)
- **Flask** - Full-featured API with multiple deployment options

![YouTube Downloader](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28.0-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- 🎬 Download videos in MP4 format
- 🎵 Extract audio as MP3
- 📊 Multiple quality options (Best, 1080p, 720p, 480p, 360p)
- 🚀 Fast and secure downloads
- 💻 Clean and responsive UI
- 🔒 No registration required
- 📱 Mobile-friendly design
- 🔄 Automatic file cleanup
- 🐳 Docker support

## 🚀 Quick Start

### Option 1: Streamlit (Easiest - Get a Public URL!)

**Deploy to Streamlit Cloud in 3 minutes:**

1. Go to https://share.streamlit.io/
2. Sign in with GitHub
3. Click "New app" and select this repo
4. Main file: `streamlit_app.py`
5. Click "Deploy"
6. **Get your public URL!** 🎉

See [**STREAMLIT_README.md**](STREAMLIT_README.md) for detailed instructions.

### Option 2: Flask (Full-Featured)

**Want to get started immediately?** Check out the [**QUICKSTART.md**](QUICKSTART.md) guide for step-by-step instructions!

#### Deploy in 1-Click:

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/sirramcharan/youtubedownloader)

**Other platforms:** See [DEPLOYMENT.md](DEPLOYMENT.md) for Railway, Fly.io, Heroku, and more!

## 📖 Documentation

- 📘 [**Quick Start Guide**](QUICKSTART.md) - Get up and running in 5 minutes
- 🚀 [**Deployment Guide**](DEPLOYMENT.md) - Detailed deployment instructions for all platforms
- 🔌 [**API Documentation**](API.md) - REST API reference for developers

## 🖼️ Screenshots

[The application features a beautiful gradient purple UI with easy-to-use controls for format selection and quality options]

## 💻 Local Installation

Want to run it on your own computer? Here's how!

### Prerequisites

- Python 3.8 or higher
- FFmpeg (for audio extraction)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/sirramcharan/youtubedownloader.git
cd youtubedownloader
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install FFmpeg:
   - **Ubuntu/Debian**: `sudo apt-get install ffmpeg`
   - **macOS**: `brew install ffmpeg`
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html)

4. Run the application:
```bash
python app.py
```

5. Open your browser and navigate to `http://localhost:5000`

## Docker Deployment

Build and run using Docker:

```bash
docker build -t youtube-downloader .
docker run -p 5000:5000 youtube-downloader
```

## 🌐 Deployment Options

This app can be deployed to multiple platforms:

| Platform | Difficulty | Free Tier | Documentation |
|----------|-----------|-----------|---------------|
| **Render** | ⭐ Easy | ✅ Yes | [Guide](DEPLOYMENT.md#option-1-deploy-to-render-recommended) |
| **Railway** | ⭐ Easy | ✅ Yes ($5 credit) | [Guide](DEPLOYMENT.md#option-2-deploy-to-railway) |
| **Fly.io** | ⭐⭐ Medium | ✅ Limited | [Guide](DEPLOYMENT.md#option-3-deploy-to-flyio) |
| **Heroku** | ⭐⭐ Medium | ❌ Paid only | [Guide](DEPLOYMENT.md#option-4-deploy-to-heroku) |
| **Docker** | ⭐⭐⭐ Advanced | N/A | [Guide](DEPLOYMENT.md#option-5-deploy-with-docker-self-hosted) |

**👉 See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions!**

## 🎯 Usage

1. **Paste a YouTube URL** into the input field
2. **Select format:**
   - 🎬 MP4 for video downloads
   - 🎵 MP3 for audio-only
3. **Choose quality** (for MP4 downloads)
4. **Click "Download Now"**
5. **Your file downloads automatically!**

### Example URLs:
- `https://www.youtube.com/watch?v=dQw4w9WgXcQ`
- `https://youtu.be/dQw4w9WgXcQ`

## 🔌 API Endpoints

This application also provides a REST API for programmatic access!

### POST `/download`
Download a YouTube video/audio

**See [API.md](API.md) for complete API documentation and examples.**

## 🛠️ Technologies Used

- **Backend:** Flask (Python)
- **Downloader:** yt-dlp
- **Video Processing:** FFmpeg
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Deployment:** Docker-ready, Platform-agnostic

## ⚠️ Limitations

- Files are automatically deleted after 1 hour to save storage
- Download speed depends on your internet connection and server location
- Some videos may be region-locked or age-restricted
- Free tier platforms may have cold start delays (~30-60 seconds)

## 📜 Legal Notice

**Important:** This tool is for personal use only. Please respect copyright laws and YouTube's Terms of Service. Only download videos you have permission to download or that are available under Creative Commons licenses.

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch:** `git checkout -b feature/amazing-feature`
3. **Commit your changes:** `git commit -m 'Add amazing feature'`
4. **Push to the branch:** `git push origin feature/amazing-feature`
5. **Open a Pull Request**

### Ideas for contributions:
- Add support for more video platforms
- Improve error handling
- Add download progress tracking
- Create mobile app wrapper
- Add playlist download support

## 📞 Support

- 🐛 **Found a bug?** [Open an issue](https://github.com/sirramcharan/youtubedownloader/issues)
- 💡 **Have a suggestion?** [Open an issue](https://github.com/sirramcharan/youtubedownloader/issues)
- 📧 **Need help?** Check our [Quick Start Guide](QUICKSTART.md) or [Deployment Guide](DEPLOYMENT.md)

## ⭐ Show Your Support

If you find this project useful, please consider:
- ⭐ **Starring the repository**
- 🍴 **Forking it** to create your own version
- 📢 **Sharing it** with others who might find it useful

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - The amazing YouTube downloader library
- [Flask](https://flask.palletsprojects.com/) - The lightweight web framework
- [FFmpeg](https://ffmpeg.org/) - For video/audio processing
- All contributors and users of this project!

---

**Made with ❤️ for easy YouTube downloads**

[⬆ Back to top](#youtube-downloader-)