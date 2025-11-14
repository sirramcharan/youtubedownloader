from flask import Flask, render_template, request, jsonify, send_file
import yt_dlp
import os
import tempfile
import uuid
from pathlib import Path
import threading
import time

app = Flask(__name__)

# Directory to store temporary downloads
DOWNLOAD_DIR = tempfile.gettempdir()
# Clean up files older than 1 hour
CLEANUP_TIME = 3600

# Dictionary to track download progress
downloads = {}

def cleanup_old_files():
    """Clean up old downloaded files"""
    while True:
        try:
            current_time = time.time()
            for filename in os.listdir(DOWNLOAD_DIR):
                filepath = os.path.join(DOWNLOAD_DIR, filename)
                if os.path.isfile(filepath):
                    file_age = current_time - os.path.getmtime(filepath)
                    if file_age > CLEANUP_TIME and (filename.endswith('.mp3') or filename.endswith('.mp4')):
                        os.remove(filepath)
        except Exception as e:
            print(f"Cleanup error: {e}")
        time.sleep(1800)  # Run cleanup every 30 minutes

# Start cleanup thread
cleanup_thread = threading.Thread(target=cleanup_old_files, daemon=True)
cleanup_thread.start()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download():
    try:
        data = request.json
        url = data.get('url')
        format_type = data.get('format', 'mp4')
        quality = data.get('quality', 'best')
        
        if not url:
            return jsonify({'error': 'URL is required'}), 400
        
        # Generate unique filename
        download_id = str(uuid.uuid4())
        
        # Configure yt-dlp options
        ydl_opts = {
            'outtmpl': os.path.join(DOWNLOAD_DIR, f'{download_id}.%(ext)s'),
            'quiet': True,
            'no_warnings': True,
        }
        
        if format_type == 'mp3':
            # Download as audio
            ydl_opts.update({
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            })
            file_ext = 'mp3'
        else:
            # Download as video
            if quality == 'best':
                ydl_opts['format'] = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
            elif quality == '1080p':
                ydl_opts['format'] = 'bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]/best'
            elif quality == '720p':
                ydl_opts['format'] = 'bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]/best'
            elif quality == '480p':
                ydl_opts['format'] = 'bestvideo[height<=480][ext=mp4]+bestaudio[ext=m4a]/best[height<=480][ext=mp4]/best'
            elif quality == '360p':
                ydl_opts['format'] = 'bestvideo[height<=360][ext=mp4]+bestaudio[ext=m4a]/best[height<=360][ext=mp4]/best'
            
            # Ensure we merge into mp4
            ydl_opts['merge_output_format'] = 'mp4'
            file_ext = 'mp4'
        
        # Download the video/audio
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            title = info.get('title', 'video')
            
        # Find the downloaded file
        downloaded_file = os.path.join(DOWNLOAD_DIR, f'{download_id}.{file_ext}')
        
        if not os.path.exists(downloaded_file):
            # Try to find the file with any extension
            for ext in ['mp3', 'mp4', 'm4a', 'webm']:
                test_file = os.path.join(DOWNLOAD_DIR, f'{download_id}.{ext}')
                if os.path.exists(test_file):
                    downloaded_file = test_file
                    file_ext = ext
                    break
        
        if not os.path.exists(downloaded_file):
            return jsonify({'error': 'Download failed - file not found'}), 500
        
        # Return the download link
        return jsonify({
            'success': True,
            'download_id': download_id,
            'filename': f'{title}.{file_ext}',
            'file_ext': file_ext
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/get-file/<download_id>/<file_ext>')
def get_file(download_id, file_ext):
    try:
        filepath = os.path.join(DOWNLOAD_DIR, f'{download_id}.{file_ext}')
        
        if not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404
        
        filename = request.args.get('filename', f'download.{file_ext}')
        
        return send_file(
            filepath,
            as_attachment=True,
            download_name=filename,
            mimetype='application/octet-stream'
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
