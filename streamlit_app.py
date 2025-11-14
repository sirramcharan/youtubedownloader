import streamlit as st
import yt_dlp
import os
import tempfile
import time
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="YouTube Downloader",
    page_icon="🎥",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    div[data-testid="stMarkdownContainer"] h1 {
        color: white;
        text-align: center;
    }
    div[data-testid="stMarkdownContainer"] p {
        color: white;
        text-align: center;
    }
    .download-card {
        background: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.markdown("# 🎥 YouTube Downloader")
st.markdown("### Download YouTube videos in MP3 or MP4 format")
st.markdown("")

# Create a container for the form
with st.container():
    # Input URL
    url = st.text_input(
        "YouTube URL:",
        placeholder="https://www.youtube.com/watch?v=...",
        help="Paste a YouTube video URL here"
    )
    
    # Format selection
    col1, col2 = st.columns(2)
    with col1:
        format_type = st.selectbox(
            "Format:",
            ["MP4 (Video)", "MP3 (Audio)"],
            help="Choose the output format"
        )
    
    # Quality selection (only for MP4)
    with col2:
        if format_type == "MP4 (Video)":
            quality = st.selectbox(
                "Quality:",
                ["Best Quality", "1080p", "720p", "480p", "360p"],
                help="Select video quality"
            )
        else:
            st.selectbox(
                "Quality:",
                ["192 kbps (Audio)"],
                disabled=True,
                help="Audio quality is fixed at 192 kbps"
            )
            quality = "best"
    
    # Download button
    download_clicked = st.button("🚀 Download Now", type="primary", use_container_width=True)

# Process download
if download_clicked:
    if not url:
        st.error("⚠️ Please enter a YouTube URL")
    elif "youtube.com" not in url and "youtu.be" not in url:
        st.error("⚠️ Please enter a valid YouTube URL")
    else:
        with st.spinner("🎬 Processing your video... This may take a moment"):
            try:
                # Determine format
                is_mp3 = format_type == "MP3 (Audio)"
                
                # Create temporary directory
                temp_dir = tempfile.mkdtemp()
                
                # Configure yt-dlp options
                ydl_opts = {
                    'outtmpl': os.path.join(temp_dir, '%(title)s.%(ext)s'),
                    'quiet': True,
                    'no_warnings': True,
                }
                
                if is_mp3:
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
                    quality_map = {
                        "Best Quality": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
                        "1080p": "bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]/best",
                        "720p": "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]/best",
                        "480p": "bestvideo[height<=480][ext=mp4]+bestaudio[ext=m4a]/best[height<=480][ext=mp4]/best",
                        "360p": "bestvideo[height<=360][ext=mp4]+bestaudio[ext=m4a]/best[height<=360][ext=mp4]/best",
                    }
                    ydl_opts['format'] = quality_map.get(quality, quality_map["Best Quality"])
                    ydl_opts['merge_output_format'] = 'mp4'
                    file_ext = 'mp4'
                
                # Download the video/audio
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=True)
                    title = info.get('title', 'video')
                
                # Find the downloaded file
                files = list(Path(temp_dir).glob(f'*.{file_ext}'))
                if not files:
                    # Try to find with any extension
                    files = list(Path(temp_dir).glob('*.*'))
                
                if files:
                    downloaded_file = files[0]
                    
                    # Read file for download
                    with open(downloaded_file, 'rb') as f:
                        file_bytes = f.read()
                    
                    # Success message
                    st.success(f"✅ Success! Your file is ready: {downloaded_file.name}")
                    
                    # Download button
                    st.download_button(
                        label=f"💾 Download {downloaded_file.name}",
                        data=file_bytes,
                        file_name=downloaded_file.name,
                        mime='application/octet-stream',
                        type="primary",
                        use_container_width=True
                    )
                    
                    # Clean up
                    try:
                        os.remove(downloaded_file)
                        os.rmdir(temp_dir)
                    except:
                        pass
                else:
                    st.error("❌ Download failed - file not found")
                    
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.info("💡 Try a different video or quality setting")

# Features section
st.markdown("---")
st.markdown("### ✨ Features")

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("**🎬 Video Downloads**")
    st.markdown("MP4 format with multiple quality options")
with col2:
    st.markdown("**🎵 Audio Extraction**")
    st.markdown("High-quality MP3 audio files")
with col3:
    st.markdown("**🚀 Fast & Secure**")
    st.markdown("No registration required")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: white;'>
        <p>Made with ❤️ for easy YouTube downloads</p>
        <p style='font-size: 0.8em;'>⚠️ Only download content you have permission to download</p>
    </div>
    """,
    unsafe_allow_html=True
)
