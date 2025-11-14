# YouTube Downloader 🎥

A simple and elegant web application to download YouTube videos in MP3 or MP4 format with quality options.

## Features

- 🎬 Download videos in MP4 format
- 🎵 Extract audio as MP3
- 📊 Multiple quality options (Best, 1080p, 720p, 480p, 360p)
- 🚀 Fast and secure downloads
- 💻 Clean and responsive UI
- 🔒 No registration required

## Live Demo

Access the application at: [Your Deployment URL]

## Local Installation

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

## Deployment Options

### Option 1: Render

1. Fork this repository
2. Go to [Render](https://render.com)
3. Create a new Web Service
4. Connect your GitHub repository
5. Use these settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`
   - Add environment variable: `PORT=10000` (or your preferred port)
6. Deploy!

### Option 2: Railway

1. Fork this repository
2. Go to [Railway](https://railway.app)
3. Create new project from GitHub repo
4. Railway will auto-detect and deploy

### Option 3: Fly.io

1. Install Fly CLI
2. Run: `fly launch`
3. Follow the prompts
4. Deploy with: `fly deploy`

### Option 4: Heroku

1. Create a `Procfile` with: `web: python app.py`
2. Deploy to Heroku:
```bash
heroku create your-app-name
git push heroku main
```

## Usage

1. Paste a YouTube URL into the input field
2. Select format (MP4 for video or MP3 for audio)
3. Choose quality (for MP4 only)
4. Click "Download Now"
5. Your file will download automatically

## API Endpoints

### POST `/download`
Download a YouTube video/audio

**Request Body:**
```json
{
  "url": "https://www.youtube.com/watch?v=...",
  "format": "mp4",
  "quality": "best"
}
```

**Response:**
```json
{
  "success": true,
  "download_id": "uuid",
  "filename": "video_title.mp4",
  "file_ext": "mp4"
}
```

### GET `/get-file/<download_id>/<file_ext>`
Retrieve the downloaded file

## Technologies Used

- **Backend**: Flask (Python)
- **Downloader**: yt-dlp
- **Video Processing**: FFmpeg
- **Frontend**: HTML, CSS, JavaScript
- **Deployment**: Docker-ready

## Limitations

- Files are automatically deleted after 1 hour to save storage
- Download speed depends on your internet connection
- Some videos may be protected and cannot be downloaded

## Legal Notice

This tool is for personal use only. Please respect copyright laws and YouTube's Terms of Service. Only download videos you have permission to download.

## Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

## License

MIT License - feel free to use this project for personal or educational purposes.

## Support

If you encounter any issues, please open an issue on GitHub.

---

Made with ❤️ for easy YouTube downloads