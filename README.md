# YouTube Subtitle Extractor

A Python tool to extract subtitles from YouTube videos and save them as beautifully formatted PDF files. Supports multiple languages including Arabic with proper right-to-left text rendering.

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## ✨ Features

- 📥 Extract subtitles from any YouTube video (if subtitles are available)
- 🌍 Support for multiple languages (English, Arabic, Spanish, French, and more)
- 📄 Save subtitles as formatted PDF files
- 💾 Optional plain text file export
- ⏱️ Automatic timestamp formatting (MM:SS)
- 🔤 Arabic text support with proper right-to-left rendering
- 🔍 Check available subtitle languages for any video
- 📦 Batch processing support

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/youtube-subtitle-extractor.git
cd youtube-subtitle-extractor

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

```python
from subtitle_extractor import main

# Extract Arabic subtitles
video_url = "https://www.youtube.com/watch?v=VIDEO_ID"
main(video_url, language='ar', output_filename='arabic_subtitles.pdf')

# Extract English subtitles
main(video_url, language='en', output_filename='english_subtitles.pdf')
```

### Run Examples

```bash
python example_usage.py
```

## 📖 Documentation

### Extract Subtitles

```python
from subtitle_extractor import main

video_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
main(
    video_url=video_url,
    language='ar',                           # Language code
    output_filename='subtitles.pdf',         # Output filename
    save_txt=True                            # Also save as .txt
)
```

### Check Available Languages

```python
from subtitle_extractor import check_available_languages, extract_video_id

video_url = "https://www.youtube.com/watch?v=VIDEO_ID"
video_id = extract_video_id(video_url)
check_available_languages(video_id)
```

### Supported Language Codes

| Language | Code | Language | Code |
|----------|------|----------|------|
| English | `en` | Arabic | `ar` |
| Spanish | `es` | French | `fr` |
| German | `de` | Italian | `it` |
| Portuguese | `pt` | Russian | `ru` |
| Japanese | `ja` | Korean | `ko` |
| Chinese | `zh` | Hindi | `hi` |

## 📁 Project Structure

```
youtube-subtitle-extractor/
│
├── subtitle_extractor.py    # Main script
├── example_usage.py          # Usage examples
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── QUICK_START.md           # Quick start guide
├── .gitignore               # Git ignore rules
└── output/                  # Output folder (auto-created)
```

## 🔧 Requirements

- Python 3.7 or higher
- Internet connection (to fetch subtitles from YouTube)
- Video must have subtitles available on YouTube

## 📦 Dependencies

- `youtube-transcript-api` - Fetch YouTube subtitles
- `fpdf` - Generate PDF files
- `arabic-reshaper` - Reshape Arabic text
- `python-bidi` - Handle bidirectional text

## 💡 Examples

### Example 1: Simple Extraction

```python
from subtitle_extractor import main

main("https://www.youtube.com/watch?v=VIDEO_ID", language='en')
```

### Example 2: Batch Processing

```python
from subtitle_extractor import main

videos = [
    {"url": "https://www.youtube.com/watch?v=ID1", "lang": "ar"},
    {"url": "https://www.youtube.com/watch?v=ID2", "lang": "en"},
]

for video in videos:
    main(video['url'], language=video['lang'])
```

### Example 3: Language Fallback

```python
from subtitle_extractor import get_subtitles

video_url = "https://www.youtube.com/watch?v=VIDEO_ID"
languages = ['ar', 'en', 'es']  # Try in this order

for lang in languages:
    transcript, error = get_subtitles(video_url, language=lang)
    if transcript:
        print(f"Found subtitles in {lang}")
        break
```

## 🐛 Troubleshooting

### "No subtitles available"
- The video doesn't have subtitles in the requested language
- Use the language checker to see available options

### Arabic text not displaying correctly in terminal
- This is normal - the PDF will render correctly
- Make sure `arabic-reshaper` and `python-bidi` are installed

### "Invalid YouTube URL"
- Supported formats:
  - `https://www.youtube.com/watch?v=VIDEO_ID`
  - `https://youtu.be/VIDEO_ID`
  - Just the `VIDEO_ID`

## ⚠️ Limitations

- Only extracts existing subtitles (doesn't generate new ones)
- Requires subtitles to be available on YouTube
- Auto-generated subtitles may contain errors
- Some videos may have region restrictions

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 👨‍💻 Author

Your Name - [@yourhandle](https://twitter.com/yourhandle)

Project Link: [https://github.com/yourusername/youtube-subtitle-extractor](https://github.com/yourusername/youtube-subtitle-extractor)

## 🙏 Acknowledgments

- [youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api) - YouTube subtitle extraction
- [FPDF](http://www.fpdf.org/) - PDF generation
- [Arabic Reshaper](https://github.com/mpcabd/python-arabic-reshaper) - Arabic text handling

## ⭐ Star History

If you find this project useful, please consider giving it a star!

---

**Note:** This tool is for personal and educational use. Please respect YouTube's Terms of Service and copyright laws.
