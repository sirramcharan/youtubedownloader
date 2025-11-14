# YouTube Downloader API Documentation

This document describes the REST API endpoints available in the YouTube Downloader application.

## Base URL

When deployed, your base URL will be:
```
https://your-app-name.render.com
```

For local development:
```
http://localhost:5000
```

## Endpoints

### 1. Get Web Interface

**Endpoint:** `GET /`

**Description:** Returns the main web interface for the YouTube downloader.

**Response:** HTML page

**Example:**
```bash
curl https://your-app.com/
```

---

### 2. Download Video/Audio

**Endpoint:** `POST /download`

**Description:** Downloads a YouTube video or extracts audio from it.

**Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
  "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
  "format": "mp4",
  "quality": "best"
}
```

**Parameters:**

| Parameter | Type | Required | Description | Valid Values |
|-----------|------|----------|-------------|--------------|
| url | string | Yes | YouTube video URL | Any valid YouTube URL |
| format | string | Yes | Output format | "mp3", "mp4" |
| quality | string | No | Video quality (ignored for mp3) | "best", "1080p", "720p", "480p", "360p" |

**Success Response:**

Status Code: `200 OK`

```json
{
  "success": true,
  "download_id": "550e8400-e29b-41d4-a716-446655440000",
  "filename": "Rick Astley - Never Gonna Give You Up.mp4",
  "file_ext": "mp4"
}
```

**Error Response:**

Status Code: `400 Bad Request` or `500 Internal Server Error`

```json
{
  "error": "URL is required"
}
```

**Example with cURL:**
```bash
curl -X POST https://your-app.com/download \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "format": "mp4",
    "quality": "720p"
  }'
```

**Example with Python:**
```python
import requests

url = "https://your-app.com/download"
data = {
    "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "format": "mp4",
    "quality": "1080p"
}

response = requests.post(url, json=data)
result = response.json()
print(result)
```

**Example with JavaScript:**
```javascript
const response = await fetch('https://your-app.com/download', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    url: 'https://www.youtube.com/watch?v=dQw4w9WgXcQ',
    format: 'mp4',
    quality: 'best'
  })
});

const data = await response.json();
console.log(data);
```

---

### 3. Download File

**Endpoint:** `GET /get-file/<download_id>/<file_ext>`

**Description:** Retrieves the downloaded file.

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| download_id | string | Yes | The download ID from the /download response |
| file_ext | string | Yes | File extension (mp3 or mp4) |
| filename | string | No | Custom filename for download (query parameter) |

**Response:** Binary file download

**Example:**
```bash
# Download the file
curl "https://your-app.com/get-file/550e8400-e29b-41d4-a716-446655440000/mp4?filename=my_video.mp4" \
  --output my_video.mp4
```

**Complete Download Flow Example:**

```python
import requests
import os

# Step 1: Request download
response = requests.post('https://your-app.com/download', json={
    'url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ',
    'format': 'mp4',
    'quality': '720p'
})

if response.status_code == 200:
    data = response.json()
    
    # Step 2: Download the file
    download_url = f"https://your-app.com/get-file/{data['download_id']}/{data['file_ext']}"
    
    file_response = requests.get(download_url, params={'filename': data['filename']})
    
    # Step 3: Save the file
    with open(data['filename'], 'wb') as f:
        f.write(file_response.content)
    
    print(f"Downloaded: {data['filename']}")
else:
    print(f"Error: {response.json()['error']}")
```

---

## Error Codes

| Status Code | Description |
|-------------|-------------|
| 200 | Success |
| 400 | Bad Request - Invalid parameters |
| 404 | File Not Found - Download ID expired or invalid |
| 500 | Internal Server Error - Download failed |

## Common Error Messages

| Error | Cause | Solution |
|-------|-------|----------|
| "URL is required" | Missing URL parameter | Provide a valid YouTube URL |
| "Please enter a valid YouTube URL" | Invalid URL format | Ensure URL contains youtube.com or youtu.be |
| "Download failed - file not found" | File processing error | Try again or check URL validity |
| "File not found" | Download ID expired | Files are deleted after 1 hour |

## Rate Limiting

Currently, there are no rate limits implemented. However:
- Downloaded files are automatically deleted after 1 hour
- Large files may take longer to process
- Concurrent downloads are supported but may slow down processing

## File Size Limits

- No explicit file size limit
- Limited by available disk space on the server
- Free tier platforms may have memory/storage constraints
- Typical limits: 500MB-2GB depending on the hosting platform

## Supported URLs

The API supports standard YouTube URLs:
- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://www.youtube.com/watch?v=VIDEO_ID&t=30s` (with timestamp)

## Notes

1. **File Cleanup:** Downloaded files are automatically deleted after 1 hour to save storage space.

2. **Quality Selection:** 
   - For MP3: Quality is fixed at 192kbps
   - For MP4: Quality can be specified, but will fall back to best available if requested quality isn't available

3. **Format Conversion:**
   - MP3: Extracts audio using FFmpeg
   - MP4: Downloads video and audio, merges if necessary

4. **Legal Notice:** This API should only be used to download content you have permission to download. Respect copyright laws and YouTube's Terms of Service.

## Development

### Running Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Install FFmpeg
# Ubuntu/Debian: sudo apt-get install ffmpeg
# macOS: brew install ffmpeg

# Run the server
python app.py

# Server will start at http://localhost:5000
```

### Testing API Endpoints

```bash
# Test the home page
curl http://localhost:5000/

# Test download endpoint
curl -X POST http://localhost:5000/download \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ", "format": "mp3"}'
```

## Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Check the main README.md for more information
- Review DEPLOYMENT.md for deployment instructions

---

**Version:** 1.0.0  
**Last Updated:** 2025-11-14
