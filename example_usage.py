"""
Example usage of the YouTube Subtitle Extractor

This file contains various examples of how to use the subtitle extractor.
Modify the video URLs and run this file to test the functionality.
"""

from subtitle_extractor import main, check_available_languages, extract_video_id

# ============================================================================
# Example 1: Extract Arabic subtitles
# ============================================================================
def example_arabic():
    print("\n" + "="*60)
    print("Example 1: Extracting Arabic Subtitles")
    print("="*60)
    
    video_url = "https://www.youtube.com/watch?v=YOUR_ARABIC_VIDEO_ID"
    
    # Extract and save as PDF
    main(
        video_url=video_url,
        language='ar',
        output_filename='output/arabic_subtitles.pdf',
        save_txt=True
    )


# ============================================================================
# Example 2: Extract English subtitles
# ============================================================================
def example_english():
    print("\n" + "="*60)
    print("Example 2: Extracting English Subtitles")
    print("="*60)
    
    video_url = "https://www.youtube.com/watch?v=YOUR_ENGLISH_VIDEO_ID"
    
    # Extract and save as PDF
    main(
        video_url=video_url,
        language='en',
        output_filename='output/english_subtitles.pdf',
        save_txt=True
    )


# ============================================================================
# Example 3: Check available languages before extracting
# ============================================================================
def example_check_languages():
    print("\n" + "="*60)
    print("Example 3: Checking Available Languages")
    print("="*60)
    
    video_url = "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"
    
    # Extract video ID
    video_id = extract_video_id(video_url)
    
    # Check available languages
    check_available_languages(video_id)
    
    # Then extract in desired language
    # main(video_url, language='ar')


# ============================================================================
# Example 4: Multiple videos in batch
# ============================================================================
def example_batch_processing():
    print("\n" + "="*60)
    print("Example 4: Batch Processing Multiple Videos")
    print("="*60)
    
    videos = [
        {"url": "https://www.youtube.com/watch?v=VIDEO_ID_1", "lang": "ar", "name": "video1_ar"},
        {"url": "https://www.youtube.com/watch?v=VIDEO_ID_2", "lang": "en", "name": "video2_en"},
        {"url": "https://www.youtube.com/watch?v=VIDEO_ID_3", "lang": "ar", "name": "video3_ar"},
    ]
    
    for video in videos:
        print(f"\nProcessing: {video['name']}")
        main(
            video_url=video['url'],
            language=video['lang'],
            output_filename=f"output/{video['name']}.pdf"
        )


# ============================================================================
# Example 5: Try multiple languages with fallback
# ============================================================================
def example_language_fallback():
    print("\n" + "="*60)
    print("Example 5: Language Fallback")
    print("="*60)
    
    video_url = "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"
    preferred_languages = ['ar', 'en', 'es']  # Try in this order
    
    for lang in preferred_languages:
        print(f"\nTrying language: {lang}")
        from subtitle_extractor import get_subtitles
        
        transcript, error = get_subtitles(video_url, language=lang)
        
        if transcript:
            print(f"✓ Found subtitles in {lang}")
            main(video_url, language=lang, output_filename=f'output/subtitles_{lang}.pdf')
            break
        else:
            print(f"✗ No subtitles in {lang}, trying next...")


# ============================================================================
# Main execution
# ============================================================================
if __name__ == "__main__":
    import os
    
    # Create output directory if it doesn't exist
    os.makedirs('output', exist_ok=True)
    
    print("="*60)
    print("YouTube Subtitle Extractor - Examples")
    print("="*60)
    print("\nChoose an example to run:")
    print("1. Extract Arabic subtitles")
    print("2. Extract English subtitles")
    print("3. Check available languages")
    print("4. Batch process multiple videos")
    print("5. Try multiple languages with fallback")
    print("0. Run all examples")
    
    try:
        choice = input("\nEnter your choice (0-5): ").strip()
        
        if choice == '1':
            example_arabic()
        elif choice == '2':
            example_english()
        elif choice == '3':
            example_check_languages()
        elif choice == '4':
            example_batch_processing()
        elif choice == '5':
            example_language_fallback()
        elif choice == '0':
            example_check_languages()
            example_arabic()
            example_english()
        else:
            print("Invalid choice. Please run again and select 0-5.")
            
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
    
    print("\n" + "="*60)
    print("Done!")
    print("="*60)
