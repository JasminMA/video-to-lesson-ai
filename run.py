"""
Complete Workflow: Extract subtitles and format as lesson in one command
"""

import os
import sys


def main():
    print("=" * 80)
    print("Video to Lesson AI - Complete Workflow")
    print("=" * 80)
    print()
    
    # Video URL - CHANGE THIS
    video_url = "https://www.youtube.com/watch?v=KEEe81Waojg"
    language = "ar"
    
    print(f"Video URL: {video_url}")
    print(f"Language: {language}")
    print()
    
    # Extract video ID
    if 'v=' in video_url:
        video_id = video_url.split('v=')[1].split('&')[0]
    elif 'youtu.be/' in video_url:
        video_id = video_url.split('youtu.be/')[1].split('?')[0]
    else:
        print("Invalid YouTube URL format")
        return
    
    subtitle_file = f"output/{video_id}_{language}.txt"
    lesson_file = f"output/{video_id}_{language}_lesson.txt"
    
    # Step 1: Extract subtitles
    print("=" * 80)
    print("STEP 1: Extracting subtitles from YouTube...")
    print("=" * 80)
    print()
    
    try:
        from extract_subtitles import main as extract_main
        success = extract_main(video_url, language, subtitle_file)
        
        if not success:
            print("\nFailed to extract subtitles. Exiting.")
            return
            
    except Exception as e:
        print(f"Error extracting subtitles: {e}")
        return
    
    # Step 2: Format with AI
    print()
    print("=" * 80)
    print("STEP 2: Formatting lesson with AI...")
    print("=" * 80)
    print()
    
    # Get lesson title
    lesson_title = input("Enter lesson title (optional, press Enter to skip): ").strip()
    
    try:
        from format_with_ai import format_lesson_with_ai
        success = format_lesson_with_ai(subtitle_file, lesson_file, lesson_title)
        
        if success:
            print()
            print("=" * 80)
            print("✓ COMPLETE!")
            print("=" * 80)
            print()
            print(f"📄 Files created:")
            print(f"  1. Subtitles: {subtitle_file}")
            print(f"  2. Lesson: {lesson_file}")
            print()
            print("📚 Your lesson is ready for studying!")
        else:
            print("\nLesson formatting failed, but subtitles are available.")
            print(f"Subtitle file: {subtitle_file}")
            
    except Exception as e:
        print(f"Error formatting lesson: {e}")
        print(f"\nBut subtitles are available: {subtitle_file}")


if __name__ == "__main__":
    main()
