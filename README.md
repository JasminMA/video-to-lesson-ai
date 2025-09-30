# Video to Lesson AI

Convert YouTube educational videos into structured study lessons using AI.

Perfect for Arabic Islamic lectures, university courses, and educational content.

---

## Quick Start

### 1. Install
```bash
pip install -r requirements.txt
```

### 2. Configure
Edit `config.py` and add your API key:

```python
LLM_PROVIDER = "gemini"  # or openai, anthropic, ollama
GEMINI_API_KEY = "your-api-key-here"
```

### 3. Set Your Video URL
Edit `extract_subtitles.py` (line 115) and replace with your video URL:

```python
if __name__ == "__main__":
    video_url = "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"  # Change this
    main(video_url, language='ar')
```

### 4. Run
```bash
# Extract subtitles
python extract_subtitles.py

# Format with AI
python format_with_ai.py
```

Done! Check the `output/` folder.

---

## What It Does

1. **Extracts** subtitles from any YouTube video
2. **Formats** them into a comprehensive study lesson using AI
3. **Outputs** clean, organized text in traditional scholarly format

**Input:** YouTube video URL  
**Output:** Detailed study lesson (TXT file)

---

## API Providers

### Free Options:

**Google Gemini** (Recommended)
```python
LLM_PROVIDER = "gemini"
GEMINI_API_KEY = "your-key"
GEMINI_MODEL = "1.5-flash"  # Free tier
```
Get key: https://makersuite.google.com/app/apikey

**Ollama** (100% Free, Offline)
```bash
ollama pull llama3
```
```python
LLM_PROVIDER = "ollama"
```

### Paid Options:

**OpenAI** (~$0.01 per video)
```python
LLM_PROVIDER = "openai"
OPENAI_API_KEY = "sk-..."
OPENAI_MODEL = "gpt-4o-mini"
```

**Anthropic** (~$0.15 per video)
```python
LLM_PROVIDER = "anthropic"
ANTHROPIC_API_KEY = "sk-ant-..."
```

---

## Configuration

Edit `config.py`:

```python
# Model settings
TEMPERATURE = 0.7      # Creativity (0.0-1.0)
MAX_TOKENS = 16000     # Output length

# Language
DEFAULT_LANGUAGE = "ar"  # Arabic
OUTPUT_LANGUAGE = "ar"

# Prompt template
PROMPT_TEMPLATE_FILE = "prompts/detailed_guide.txt"
```

---

## File Structure

```
video-to-lesson-ai/
├── extract_subtitles.py     # Extract from YouTube
├── format_with_ai.py         # Format with AI
├── config.py                 # Your settings
├── prompts/                  # Prompt templates
│   └── detailed_guide.txt   # Default prompt
├── output/                   # Generated lessons
└── requirements.txt          # Dependencies
```

---

## Usage Examples

### Basic:
```bash
python extract_subtitles.py
# Enter URL: https://www.youtube.com/watch?v=VIDEO_ID

python format_with_ai.py
# Enter title: My Lesson
```

### Change Language:
```bash
# For English videos
python extract_subtitles.py
# Enter language: en
```

### Longer Videos:
For videos over 1 hour, use Gemini Pro:
```python
GEMINI_MODEL = "1.5-pro"
MAX_TOKENS = 30000
```

---

## Output Format

The AI creates lessons in traditional Islamic scholarly style:

```
الدرس: غزوة الأحزاب

---

المقدمة
[Complete introduction with context]

---

المحتوى الرئيسي

**الموضوع الأول**
[Detailed explanation with examples]

• نقطة مهمة
• نقطة مهمة أخرى

**الموضوع الثاني**
[More detailed content...]

---

الفوائد والدروس
• الفائدة الأولى...
• الفائدة الثانية...

---

الخلاصة
[Comprehensive summary]
```

---

## Requirements

- Python 3.7+
- Internet connection
- API key (Gemini/OpenAI/Anthropic) or Ollama installed

---

## Troubleshooting

**"No module named 'google.generativeai'"**
```bash
pip install google-generativeai
```

**"Invalid API key"**
- Check your key in `config.py`
- Verify at provider's website

**"Subtitle file not found"**
- Run `extract_subtitles.py` first
- Check video has subtitles enabled

**Output too short**
- Increase `MAX_TOKENS` in `config.py`
- Use better model (Gemini Pro or GPT-4)

---

## Tips

- Use **Gemini Pro** for long videos (1+ hour)
- Use **Gemini Flash** for short videos (free)
- Set `TEMPERATURE = 0.3` for consistent output
- Check `prompts/detailed_guide.txt` to customize format

---

## License

Free for educational use.
