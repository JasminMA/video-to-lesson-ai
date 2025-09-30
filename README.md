# 🤖 AI-Powered YouTube Lesson Processor

Extract YouTube subtitles and transform them into structured study materials using AI (OpenAI, Claude, Gemini, or local models).

Perfect for Arabic educational content and any language!

---

## 🌟 Features

✅ **Extract subtitles** from any YouTube video
✅ **AI-powered formatting** using GPT-4, Claude, Gemini, or Ollama
✅ **Multiple output formats**: Detailed lessons, concise summaries, flashcards
✅ **Configurable prompts**: Customize the AI's behavior
✅ **Multi-language support**: Works with Arabic, English, and more
✅ **Multiple LLM providers**: Use your preferred AI service

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Keys

Edit `config.py` and add your API key:

```python
# Choose your provider
LLM_PROVIDER = "openai"  # or "anthropic", "gemini", "ollama"

# Add your API key
OPENAI_API_KEY = "sk-your-key-here"
```

### 3. Run the Complete Workflow

```bash
# Extract subtitles
python extract_subtitles.py

# Format with AI
python format_with_ai.py
```

---

## 📋 Supported LLM Providers

### OpenAI (GPT-4, GPT-3.5)
```python
LLM_PROVIDER = "openai"
OPENAI_API_KEY = "sk-..."
OPENAI_MODEL = "gpt-4o-mini"  # or gpt-4, gpt-3.5-turbo
```
**Get API key**: https://platform.openai.com/api-keys

### Anthropic (Claude)
```python
LLM_PROVIDER = "anthropic"
ANTHROPIC_API_KEY = "sk-ant-..."
ANTHROPIC_MODEL = "claude-3-5-sonnet-20241022"
```
**Get API key**: https://console.anthropic.com/

### Google Gemini
```python
LLM_PROVIDER = "gemini"
GEMINI_API_KEY = "..."
GEMINI_MODEL = "gemini-1.5-flash"
```
**Get API key**: https://makersuite.google.com/app/apikey

### Ollama (Local/Free)
```python
LLM_PROVIDER = "ollama"
OLLAMA_MODEL = "llama3"
```
**Install Ollama**: https://ollama.com/download
Then run: `ollama pull llama3`

---

## 🎨 Output Formats

### 1. Standard Lesson Format (Default)
Structured study material with sections, bullets, and highlights.

```bash
python format_with_ai.py
```

Uses: `prompts/lesson_formatter.txt`

### 2. Concise Summary
Quick review sheet for exam preparation.

```python
# In config.py
PROMPT_TEMPLATE_FILE = "prompts/summary.txt"
```

### 3. Detailed Study Guide
Comprehensive guide with examples, questions, and connections.

```python
# In config.py
PROMPT_TEMPLATE_FILE = "prompts/detailed_guide.txt"
```

### 4. Flashcards
Question-answer pairs for Anki/Quizlet.

```python
# In config.py
PROMPT_TEMPLATE_FILE = "prompts/flashcards.txt"
```

---

## 🛠️ Configuration Options

Edit `config.py` to customize:

```python
# Model Settings
TEMPERATURE = 0.7          # Creativity (0.0-1.0)
MAX_TOKENS = 4000          # Response length

# Language
DEFAULT_LANGUAGE = "ar"    # Input language
OUTPUT_LANGUAGE = "ar"     # Output language
```

---

## 📝 Custom Prompts

Create your own prompt template in the `prompts/` folder:

1. Create a new `.txt` file in `prompts/`
2. Write your system prompt
3. Update `config.py`:
   ```python
   PROMPT_TEMPLATE_FILE = "prompts/your_template.txt"
   ```

---

## 💰 Cost Comparison

Approximate costs for processing a 1-hour video (~10,000 words):

| Provider | Model | Cost | Speed |
|----------|-------|------|-------|
| OpenAI | GPT-4o-mini | ~$0.01 | Fast |
| OpenAI | GPT-4 | ~$0.30 | Medium |
| Anthropic | Claude Haiku | ~$0.01 | Very Fast |
| Anthropic | Claude Sonnet | ~$0.15 | Fast |
| Google | Gemini Flash | ~$0.00 | Very Fast |
| Ollama | Llama 3 | FREE | Medium (local) |

---

## 📖 Complete Workflow Example

```bash
# 1. Extract subtitles from YouTube
python extract_subtitles.py
# Enter URL: https://www.youtube.com/watch?v=KEEe81Waojg
# Output: output/KEEe81Waojg_ar.txt

# 2. Format with AI (will ask for lesson title)
python format_with_ai.py
# Output: output/KEEe81Waojg_ar_AI_lesson.txt

# Done! Open the lesson file and start studying 📚
```

---

## 📁 Project Structure

```
youtube-subtitle-extractor/
│
├── config.py                      # ⚙️ Configuration (add your API keys here)
├── extract_subtitles.py          # 📥 Extract subtitles from YouTube
├── format_with_ai.py              # 🤖 AI-powered lesson formatter
│
├── prompts/                       # 📝 Prompt templates
│   ├── lesson_formatter.txt      # Standard lesson format
│   ├── summary.txt                # Concise summary
│   ├── detailed_guide.txt         # Detailed study guide
│   └── flashcards.txt             # Flashcard format
│
├── requirements.txt               # 📦 Python dependencies
├── README.md                      # 📖 This file
│
└── output/                        # 📂 Output folder
    ├── VIDEO_ID_ar.txt           # Raw subtitles
    └── VIDEO_ID_ar_AI_lesson.txt # Formatted lesson
```

---

## 🎯 Use Cases

- **University Students**: Convert lecture recordings to study notes
- **Arabic Learners**: Format Arabic lessons for easier studying
- **Teachers**: Create study materials from educational videos
- **Exam Prep**: Generate quick summaries and flashcards
- **Online Courses**: Format course videos into text materials
- **Self-Study**: Organize YouTube educational content

---

## 🆘 Troubleshooting

### "No module named 'openai'"
```bash
pip install openai
```

### "Invalid API key"
- Check your API key in `config.py`
- Make sure there are no extra spaces
- Verify the key is valid at the provider's website

### "Subtitle file not found"
- Run `extract_subtitles.py` first
- Check that the video has subtitles enabled on YouTube

### "Response is cut off"
- Increase `MAX_TOKENS` in `config.py`
- Try splitting long videos into segments

### Arabic text shows as boxes
- This is normal in some terminals
- The file is correctly encoded (UTF-8)
- Open the output file in a proper text editor

---

## 🔧 Advanced Usage

### Process Multiple Videos

Create a batch script:

```python
from extract_subtitles import main as extract
from format_with_ai import format_lesson_with_ai

videos = [
    ("https://www.youtube.com/watch?v=VIDEO1", "Lesson 1"),
    ("https://www.youtube.com/watch?v=VIDEO2", "Lesson 2"),
]

for url, title in videos:
    video_id = url.split('v=')[1]
    subtitle_file = f"output/{video_id}_ar.txt"
    lesson_file = f"output/{video_id}_ar_lesson.txt"
    
    extract(url, 'ar', subtitle_file)
    format_lesson_with_ai(subtitle_file, lesson_file, title)
```

### Use Different Models for Different Tasks

```python
# config.py
# Use fast/cheap model for extraction validation
# Use powerful model for final formatting
```

---

## 📄 License

Free for educational use.

---

## 🙏 Credits

- YouTube subtitle extraction: yt-dlp
- AI formatting: OpenAI, Anthropic, Google
- Arabic text processing: UTF-8 encoding

---

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Verify your API keys and configuration
3. Make sure all dependencies are installed

Happy studying! 📚✨
