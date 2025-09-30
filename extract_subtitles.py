"""
Clean YouTube Subtitle Extractor
Creates TXT file with Arabic subtitles (always works)
"""

import subprocess
import json
import os
import shutil


def check_ytdlp_installed():
    """Check if yt-dlp is installed"""
    try:
        result = subprocess.run(['yt-dlp', '--version'], 
                              capture_output=True, text=True, timeout=5)
        return result.returncode == 0
    except:
        return False


def download_subtitles(video_url, language='ar'):
    """Download subtitles using yt-dlp"""
    print(f"\nDownloading subtitles...")
    print(f"Video: {video_url}")
    print(f"Language: {language}")
    
    os.makedirs('temp', exist_ok=True)
    
    cmd = [
        'yt-dlp',
        '--write-auto-subs',
        '--write-subs',
        '--sub-lang', language,
        '--sub-format', 'json3',
        '--skip-download',
        '--output', 'temp/subtitle',
        video_url
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        
        if result.returncode == 0:
            for file in os.listdir('temp'):
                if file.endswith(f'.{language}.json3'):
                    return os.path.join('temp', file), None
            return None, "Subtitle file not found"
        else:
            return None, f"yt-dlp failed: {result.stderr[:200]}"
            
    except Exception as e:
        return None, f"Error: {str(e)}"


def parse_subtitles(subtitle_file):
    """Parse JSON3 subtitle file"""
    try:
        with open(subtitle_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        transcript = []
        
        if 'events' in data:
            for event in data['events']:
                if 'segs' in event and event.get('segs'):
                    start = event.get('tStartMs', 0) / 1000
                    text = ''.join([seg.get('utf8', '') for seg in event['segs']])
                    
                    if text.strip():
                        transcript.append({
                            'start': start,
                            'text': text.strip()
                        })
        
        print(f"✓ Parsed {len(transcript)} subtitle entries")
        return transcript, None
        
    except Exception as e:
        return None, f"Error parsing: {e}"


def format_timestamp(seconds):
    """Convert seconds to MM:SS"""
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{minutes:02d}:{secs:02d}"


def save_to_txt(transcript, output_filename, video_url):
    """Save subtitles to text file"""
    try:
        with open(output_filename, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("YouTube Video Subtitles\n")
            f.write("="*70 + "\n")
            f.write(f"Video: {video_url}\n")
            f.write(f"Total Entries: {len(transcript)}\n")
            f.write("="*70 + "\n\n")
            
            for entry in transcript:
                timestamp = format_timestamp(entry['start'])
                f.write(f"[{timestamp}] {entry['text']}\n")
        
        print(f"✓ Subtitles saved: {output_filename}")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def main(video_url, language='ar', output_filename=None):
    """Main function"""
    print("="*70)
    print("YouTube Subtitle Extractor")
    print("="*70)
    
    # Check yt-dlp
    if not check_ytdlp_installed():
        print("\n✗ yt-dlp is not installed!")
        print("\nInstall it with:")
        print("  pip install yt-dlp")
        return False
    
    # Create output directory
    os.makedirs('output', exist_ok=True)
    
    # Download subtitles
    subtitle_file, error = download_subtitles(video_url, language)
    if error:
        print(f"✗ {error}")
        return False
    
    # Parse subtitles
    transcript, error = parse_subtitles(subtitle_file)
    if error:
        print(f"✗ {error}")
        return False
    
    # Generate filename if not provided
    if output_filename is None:
        video_id = video_url.split('v=')[-1].split('&')[0] if 'v=' in video_url else 'subtitles'
        output_filename = f"output/{video_id}_{language}.txt"
    
    # Save to text file
    success = save_to_txt(transcript, output_filename, video_url)
    
    # Cleanup temp files
    try:
        shutil.rmtree('temp')
        print("✓ Cleaned up temp files")
    except:
        pass
    
    if success:
        print("\n" + "="*70)
        print("✓ SUCCESS!")
        print("="*70)
        print(f"\nOutput: {output_filename}")
        print(f"Entries: {len(transcript)}")
        print("\nThe TXT file contains all Arabic subtitles with timestamps.")
        print("You can:")
        print("  - Open it directly to read")
        print("  - Convert to PDF using any online tool")
        print("  - Copy/paste into documents")
        return True
    
    return False


if __name__ == "__main__":
    video_url = "https://www.youtube.com/watch?v=KEEe81Waojg"
    main(video_url, language='ar')
