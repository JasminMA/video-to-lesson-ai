"""
AI-Powered Lesson Formatter
Supports multiple LLM providers: OpenAI, Anthropic, Google Gemini, Ollama, Custom APIs
"""

import os
import json
import requests
from typing import Optional


class LLMClient:
    """Universal LLM client supporting multiple providers"""
    
    def __init__(self, provider: str, api_key: str, model: str, base_url: Optional[str] = None):
        self.provider = provider.lower()
        self.api_key = api_key
        self.model = model
        self.base_url = base_url
        
    def generate(self, system_prompt: str, user_message: str, temperature: float = 0.7, max_tokens: int = 4000) -> str:
        """Generate response from LLM"""
        
        if self.provider == "openai":
            return self._call_openai(system_prompt, user_message, temperature, max_tokens)
        elif self.provider == "anthropic":
            return self._call_anthropic(system_prompt, user_message, temperature, max_tokens)
        elif self.provider == "gemini":
            return self._call_gemini(system_prompt, user_message, temperature, max_tokens)
        elif self.provider == "ollama":
            return self._call_ollama(system_prompt, user_message, temperature, max_tokens)
        elif self.provider == "custom":
            return self._call_custom(system_prompt, user_message, temperature, max_tokens)
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")
    
    def _call_openai(self, system_prompt: str, user_message: str, temperature: float, max_tokens: int) -> str:
        """Call OpenAI API"""
        try:
            import openai
            client = openai.OpenAI(api_key=self.api_key)
            
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                temperature=temperature,
                max_tokens=max_tokens
            )
            
            return response.choices[0].message.content
            
        except ImportError:
            print("✗ OpenAI library not installed. Run: pip install openai")
            raise
        except Exception as e:
            print(f"✗ OpenAI API error: {e}")
            raise
    
    def _call_anthropic(self, system_prompt: str, user_message: str, temperature: float, max_tokens: int) -> str:
        """Call Anthropic (Claude) API"""
        try:
            import anthropic
            client = anthropic.Anthropic(api_key=self.api_key)
            
            response = client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                temperature=temperature,
                system=system_prompt,
                messages=[
                    {"role": "user", "content": user_message}
                ]
            )
            
            return response.content[0].text
            
        except ImportError:
            print("✗ Anthropic library not installed. Run: pip install anthropic")
            raise
        except Exception as e:
            print(f"✗ Anthropic API error: {e}")
            raise
    
    def _call_gemini(self, system_prompt: str, user_message: str, temperature: float, max_tokens: int) -> str:
        """Call Google Gemini API"""
        try:
            import google.generativeai as genai
            genai.configure(api_key=self.api_key)
            
            model = genai.GenerativeModel(
                model_name=self.model,
                system_instruction=system_prompt
            )
            
            response = model.generate_content(
                user_message,
                generation_config=genai.types.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens
                )
            )
            
            return response.text
            
        except ImportError:
            print("✗ Google Generative AI library not installed. Run: pip install google-generativeai")
            raise
        except Exception as e:
            print(f"✗ Gemini API error: {e}")
            raise
    
    def _call_ollama(self, system_prompt: str, user_message: str, temperature: float, max_tokens: int) -> str:
        """Call Ollama (local LLM)"""
        try:
            url = f"{self.base_url}/api/chat"
            
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                "stream": False,
                "options": {
                    "temperature": temperature,
                    "num_predict": max_tokens
                }
            }
            
            response = requests.post(url, json=payload)
            response.raise_for_status()
            
            return response.json()["message"]["content"]
            
        except Exception as e:
            print(f"✗ Ollama API error: {e}")
            print("Make sure Ollama is running: ollama serve")
            raise
    
    def _call_custom(self, system_prompt: str, user_message: str, temperature: float, max_tokens: int) -> str:
        """Call custom OpenAI-compatible API"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                "temperature": temperature,
                "max_tokens": max_tokens
            }
            
            response = requests.post(self.base_url, headers=headers, json=payload)
            response.raise_for_status()
            
            return response.json()["choices"][0]["message"]["content"]
            
        except Exception as e:
            print(f"✗ Custom API error: {e}")
            raise


def load_config():
    """Load configuration from config.py"""
    try:
        import config
        return config
    except ImportError:
        print("✗ config.py not found!")
        print("Please copy config.py.example to config.py and add your API keys")
        raise


def load_prompt_template(template_file: str) -> str:
    """Load prompt template from file"""
    try:
        with open(template_file, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"✗ Prompt template not found: {template_file}")
        print("Using default prompt...")
        return "You are a helpful assistant that formats educational content."


def read_subtitles(subtitle_file: str) -> str:
    """Read subtitle file"""
    try:
        with open(subtitle_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove header lines
        lines = []
        for line in content.split('\n'):
            if line.startswith('=') or 'YouTube' in line or line.startswith('Video:') or line.startswith('Total'):
                continue
            if line.strip():
                lines.append(line)
        
        return '\n'.join(lines)
        
    except Exception as e:
        print(f"✗ Error reading subtitle file: {e}")
        raise


def format_lesson_with_ai(subtitle_file: str, output_file: str, lesson_title: str = ""):
    """Main function to format lesson using AI"""
    
    print("=" * 80)
    print("🤖 AI-Powered Lesson Formatter")
    print("=" * 80)
    print()
    
    # Load configuration
    print("Loading configuration...")
    cfg = load_config()
    
    # Initialize LLM client
    print(f"Initializing {cfg.LLM_PROVIDER.upper()} API...")
    
    if cfg.LLM_PROVIDER == "openai":
        client = LLMClient("openai", cfg.API_KEY, cfg.OPENAI_MODEL)
    elif cfg.LLM_PROVIDER == "anthropic":
        client = LLMClient("anthropic", cfg.API_KEY, cfg.ANTHROPIC_MODEL)
    elif cfg.LLM_PROVIDER == "gemini":
        client = LLMClient("gemini", cfg.API_KEY, cfg.GEMINI_MODEL)
    elif cfg.LLM_PROVIDER == "ollama":
        client = LLMClient("ollama", "", cfg.OLLAMA_MODEL, cfg.OLLAMA_BASE_URL)
    elif cfg.LLM_PROVIDER == "custom":
        client = LLMClient("custom", cfg.CUSTOM_API_KEY, cfg.CUSTOM_MODEL, cfg.CUSTOM_API_URL)
    else:
        print(f"✗ Unsupported provider: {cfg.LLM_PROVIDER}")
        return False
    
    # Load prompt template
    print("Loading prompt template...")
    system_prompt = load_prompt_template(cfg.PROMPT_TEMPLATE_FILE)
    
    # Read subtitles
    print(f"Reading subtitles from: {subtitle_file}")
    subtitles = read_subtitles(subtitle_file)
    
    # Check subtitle length
    subtitle_length = len(subtitles)
    print(f"Subtitle length: {subtitle_length} characters")
    
    if subtitle_length > 50000:
        print("⚠️  Warning: Subtitle is very long. This may take a while...")
    
    # Create user message
    user_message = f"""Please format the following video subtitles into a well-structured study lesson.

{"Title: " + lesson_title if lesson_title else ""}

Raw Subtitles:
{subtitles}

Please create a comprehensive, well-organized lesson document that students can use for studying. Include all relevant sections (introduction, main content, important points, examples, summary, etc.) as appropriate for the content."""
    
    # Generate formatted lesson
    print(f"\n🤖 Generating formatted lesson with {cfg.LLM_PROVIDER}...")
    print("This may take 30-60 seconds...")
    
    try:
        formatted_lesson = client.generate(
            system_prompt=system_prompt,
            user_message=user_message,
            temperature=cfg.TEMPERATURE,
            max_tokens=cfg.MAX_TOKENS
        )
        
        # Save to file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(formatted_lesson)
        
        print("\n" + "=" * 80)
        print("✓ SUCCESS!")
        print("=" * 80)
        print(f"\n📄 Formatted lesson saved to: {output_file}")
        print(f"📊 Output length: {len(formatted_lesson)} characters")
        print(f"\n🎓 Your AI-formatted lesson is ready for studying!")
        
        return True
        
    except Exception as e:
        print(f"\n✗ Error generating lesson: {e}")
        return False


def main():
    """Example usage"""
    
    # Check if subtitle file exists
    subtitle_file = "output/KEEe81Waojg_ar.txt"
    
    if not os.path.exists(subtitle_file):
        print(f"✗ Subtitle file not found: {subtitle_file}")
        print("\nPlease run extract_subtitles.py first to extract subtitles.")
        return
    
    # Output file
    output_file = "output/KEEe81Waojg_ar_AI_lesson.txt"
    
    # Get lesson title (optional)
    lesson_title = input("Enter lesson title (optional, press Enter to skip): ").strip()
    
    # Format with AI
    format_lesson_with_ai(subtitle_file, output_file, lesson_title)


if __name__ == "__main__":
    main()
