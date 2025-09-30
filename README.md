# YouTube Subtitle Extractor

Extract subtitles from YouTube videos and save as text files with full Arabic support.

## Quick Start

### 1. Install yt-dlp
```bash
pip install yt-dlp
```

### 2. Run the script
```bash
python extract_subtitles.py
```

## Usage

### Extract subtitles from your video
Edit `extract_subtitles.py` and change the video URL:
```python
video_url = "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"
main(video_url, language='ar')
```

### Change language
```python
main(video_url, language='en')  # English
main(video_url, language='ar')  # Arabic
main(video_url, language='es')  # Spanish
```

### Custom output filename
```python
main(video_url, language='ar', output_filename='output/my_subtitles.txt')
```

## Output

The script creates a TXT file with:
- Video information
- Timestamps (MM:SS format)
- All subtitle text (full Arabic support)

Example output:
```
======================================================================
YouTube Video Subtitles
======================================================================
Video: https://www.youtube.com/watch?v=KEEe81Waojg
Total Entries: 752
======================================================================

[00:04] السلام عليكم ورحمه الله وبركاته بسم الله
[00:06] الرحمن الرحيم الحمد لله رب العالمين وصل
...
```

## Features

✅ Simple and clean code
✅ Full Arabic text support (UTF-8)
✅ Timestamps for each subtitle
✅ Works with auto-generated subtitles
✅ No PDF encoding issues
✅ Easy to read and edit

## Convert to PDF

If you need PDF format:
1. Open the TXT file
2. Use any online TXT to PDF converter
3. Or use Word/Google Docs: File > Download as PDF

## Troubleshooting

### "yt-dlp not installed"
```bash
pip install yt-dlp
```

### "Subtitle file not found"
- Make sure the video has subtitles enabled
- Check the language code is correct
- Try 'ar' for Arabic, 'en' for English

### Arabic text shows as boxes
- This is a viewer issue, the file is correct
- Try opening with: Notepad, VS Code, or any UTF-8 editor

## File Structure

```
youtube-subtitle-extractor/
├── extract_subtitles.py   # Main script (use this!)
├── requirements.txt       # Just yt-dlp
├── README.md             # This file
└── output/               # Output folder for TXT files
```

## Why TXT only?

- ✅ Always works with Arabic
- ✅ No encoding issues
- ✅ Easy to read and edit
- ✅ Can convert to PDF anytime
- ✅ Universal format
- ✅ Smaller file size

## Requirements

- Python 3.7+
- yt-dlp (installed via pip)
- Internet connection
