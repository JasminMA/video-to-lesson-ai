from youtube_transcript_api import YouTubeTranscriptApi
from fpdf import FPDF
import arabic_reshaper
from bidi.algorithm import get_display
import sys

class SubtitlePDF(FPDF):
    """Custom PDF class with header and footer"""
    
    def __init__(self, title="YouTube Video Subtitles"):
        super().__init__()
        self.title_text = title
    
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, self.title_text, 0, 1, 'C')
        self.ln(5)
    
    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')


def extract_video_id(video_url):
    """
    Extract video ID from YouTube URL
    Supports formats:
    - https://www.youtube.com/watch?v=VIDEO_ID
    - https://youtu.be/VIDEO_ID
    """
    try:
        if "youtu.be/" in video_url:
            return video_url.split("youtu.be/")[1].split("?")[0]
        elif "youtube.com" in video_url:
            return video_url.split("v=")[1].split("&")[0]
        else:
            # Assume it's just the video ID
            return video_url
    except Exception as e:
        raise ValueError(f"Invalid YouTube URL format: {video_url}")


def format_arabic_text(text):
    """
    Format Arabic text for proper display in PDF
    Handles right-to-left text rendering
    """
    try:
        reshaped_text = arabic_reshaper.reshape(text)
        bidi_text = get_display(reshaped_text)
        return bidi_text
    except Exception as e:
        print(f"Warning: Could not format Arabic text: {e}")
        return text


def check_available_languages(video_id):
    """
    Check and display all available subtitle languages for a video
    """
    try:
        transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
        print("\n" + "="*50)
        print("Available subtitle languages:")
        print("="*50)
        
        for transcript in transcript_list:
            auto_gen = "[Auto-generated]" if transcript.is_generated else "[Manual]"
            translatable = "[Translatable]" if transcript.is_translatable else ""
            print(f"  - {transcript.language} ({transcript.language_code}) {auto_gen} {translatable}")
        
        print("="*50 + "\n")
        return True
    except Exception as e:
        print(f"Could not list languages: {e}")
        return False


def get_subtitles(video_url, language='en'):
    """
    Extract subtitles from YouTube video
    
    Args:
        video_url: YouTube video URL or video ID
        language: Language code (e.g., 'en', 'ar', 'es')
    
    Returns:
        tuple: (transcript, error_message)
    """
    video_id = extract_video_id(video_url)
    
    try:
        print(f"Fetching subtitles for video ID: {video_id}")
        print(f"Requested language: {language}")
        
        transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=[language])
        print(f"✓ Successfully retrieved {len(transcript)} subtitle entries")
        return transcript, None
        
    except Exception as e:
        error_msg = f"Error fetching subtitles: {e}"
        print(f"✗ {error_msg}")
        
        # Try to show available languages
        print("\nAttempting to list available languages...")
        check_available_languages(video_id)
        
        return None, error_msg


def format_timestamp(seconds):
    """
    Convert seconds to MM:SS format
    """
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{minutes:02d}:{secs:02d}"


def save_subtitles_to_pdf(transcript, output_filename, language='en', video_url='', video_title=''):
    """
    Save subtitles to PDF with proper formatting
    
    Args:
        transcript: List of subtitle entries
        output_filename: Output PDF filename
        language: Language code for text formatting
        video_url: Original video URL
        video_title: Optional video title
    """
    print(f"\nCreating PDF: {output_filename}")
    
    # Create PDF
    pdf = SubtitlePDF(title=video_title if video_title else "YouTube Video Subtitles")
    pdf.add_page()
    
    # Add video information
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 8, 'Video Information:', 0, 1)
    
    pdf.set_font('Arial', '', 9)
    if video_title:
        pdf.multi_cell(0, 5, f"Title: {video_title}")
    pdf.multi_cell(0, 5, f"URL: {video_url}")
    pdf.cell(0, 5, f"Language: {language}", 0, 1)
    pdf.cell(0, 5, f"Total Entries: {len(transcript)}", 0, 1)
    pdf.ln(5)
    
    # Add separator line
    pdf.set_draw_color(200, 200, 200)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(8)
    
    # Add subtitles
    pdf.set_font('Arial', '', 10)
    
    for i, entry in enumerate(transcript, 1):
        timestamp = format_timestamp(entry['start'])
        text = entry['text']
        
        # Format Arabic text if needed
        if language == 'ar':
            text = format_arabic_text(text)
        
        # Add timestamp in bold
        pdf.set_font('Arial', 'B', 9)
        pdf.cell(20, 6, f"[{timestamp}]", 0, 0)
        
        # Add text
        pdf.set_font('Arial', '', 10)
        # Calculate remaining width for text
        remaining_width = 190 - 20
        pdf.multi_cell(remaining_width, 6, text)
        pdf.ln(1)
        
        # Progress indicator
        if i % 50 == 0:
            print(f"  Processing: {i}/{len(transcript)} entries...")
    
    # Save PDF
    try:
        pdf.output(output_filename)
        print(f"✓ PDF saved successfully: {output_filename}")
        return True
    except Exception as e:
        print(f"✗ Error saving PDF: {e}")
        return False


def save_subtitles_to_txt(transcript, output_filename, language='en'):
    """
    Save subtitles to plain text file as backup
    """
    try:
        with open(output_filename, 'w', encoding='utf-8') as f:
            for entry in transcript:
                timestamp = format_timestamp(entry['start'])
                text = entry['text']
                f.write(f"[{timestamp}] {text}\n")
        
        print(f"✓ Text file saved: {output_filename}")
        return True
    except Exception as e:
        print(f"✗ Error saving text file: {e}")
        return False


def main(video_url, language='en', output_filename=None, save_txt=True):
    """
    Main function to extract and save subtitles
    
    Args:
        video_url: YouTube video URL
        language: Language code (default: 'en')
        output_filename: Custom output filename (default: auto-generated)
        save_txt: Also save as text file (default: True)
    """
    print("="*60)
    print("YouTube Subtitle Extractor")
    print("="*60)
    
    # Extract video ID for filename
    try:
        video_id = extract_video_id(video_url)
    except ValueError as e:
        print(f"Error: {e}")
        return False
    
    # Generate output filename if not provided
    if output_filename is None:
        output_filename = f"subtitles_{video_id}_{language}.pdf"
    
    # Get subtitles
    transcript, error = get_subtitles(video_url, language)
    
    if error or transcript is None:
        print("\n✗ Failed to extract subtitles")
        return False
    
    # Save to PDF
    pdf_success = save_subtitles_to_pdf(
        transcript, 
        output_filename, 
        language, 
        video_url
    )
    
    # Optionally save to text file
    if save_txt and pdf_success:
        txt_filename = output_filename.replace('.pdf', '.txt')
        save_subtitles_to_txt(transcript, txt_filename, language)
    
    print("\n" + "="*60)
    print("✓ Process completed successfully!")
    print("="*60)
    return True


if __name__ == "__main__":
    # Example usage - modify these values
    
    # Example 1: Arabic video
    video_url = "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"
    main(video_url, language='ar', output_filename='arabic_subtitles.pdf')
    
    # Example 2: English video
    # video_url = "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"
    # main(video_url, language='en', output_filename='english_subtitles.pdf')
    
    # Example 3: Using command line arguments
    # if len(sys.argv) > 1:
    #     video_url = sys.argv[1]
    #     language = sys.argv[2] if len(sys.argv) > 2 else 'en'
    #     main(video_url, language=language)
