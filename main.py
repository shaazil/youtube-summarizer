import argparse
from src.video_id import extract_video_id
from src.transcript import get_transcript
from src.cleaner import clean_transcript
from src.summarizer import TextSummarizer

def main():
    parser = argparse.ArgumentParser(description="Youtube video summarizer")
    parser.add_argument("url", help="enter youtube video url")
    parser.add_argument(
        "--type",
        choices=["short", "medium", "long"],
        default="medium",
        help="Choose summary length default set to medium."
    )
    parser.add_argument(
        "--max_chars",
        type=int,
        default=25_000,
        help="Choose max_char length default set to 25000."
    )
    
    args = parser.parse_args()
    
    print(f"🎥 Processing: {args.url}\n")
    
    print("📌 Extracting video ID...")
    video_id = extract_video_id(args.url)
    
    if not video_id:
        print("❌ Could not extract video ID")
        return
    
    print(f"✅ Video ID: {video_id}\n")
    
    print("📝 Fetching transcript...")
    raw_transcript = get_transcript(video_id)
    
    if not raw_transcript:
        print("❌ Could not fetch transcript")
        print("ℹ️  Make sure the video has captions available")
        return
    
    print("✅ Transcript fetched!\n")
    
    print("🧹 Cleaning transcript...")
    cleaned = clean_transcript(raw_transcript)
    
    if not cleaned or not cleaned.strip():
        print("❌ Transcript is empty after cleaning")
        return
    
    print(f"✅ Cleaned: {len(cleaned)} characters\n")
    
    if len(cleaned) > args.max_chars:
        print(f"❌ Transcript too long: {len(cleaned)} chars")
        print(f"   Maximum allowed: {args.max_chars} chars")
        print("\n💡 Try:")
        print("   - Increase --max_chars")
        print("   - Use a cloud API for longer videos")
        return
    
    print("--- TRANSCRIPT PREVIEW ---")
    print(cleaned[:500] + "...")
    print("-" * 50 + "\n")
    
    print("🤖 Generating summary (this takes 30-60 seconds)...\n")
    
    length_settings = {
        "short": {
            "chunk_size": 300,
            "first_pass_max": 130,
            "first_pass_min": 40,
            "final_pass_max": 150,
            "final_pass_min": 60
        },
        "medium": {
            "chunk_size": 400,
            "first_pass_max": 180,
            "first_pass_min": 70,
            "final_pass_max": 250,
            "final_pass_min": 120
        },
        "long": {
            "chunk_size": 500,
            "first_pass_max": 250,
            "first_pass_min": 100,
            "final_pass_max": 400,
            "final_pass_min": 200
        }
    }
    
    settings = length_settings.get(args.type, length_settings["medium"])
    
    try:
        summarizer = TextSummarizer()
        summary = summarizer.summarize_text(
            cleaned,
            chunk_size=settings["chunk_size"],
            first_pass_max=settings["first_pass_max"],
            first_pass_min=settings["first_pass_min"],
            final_pass_max=settings["final_pass_max"],
            final_pass_min=settings["final_pass_min"]
        )
        
        print("\n" + "="*60)
        print("📊 SUMMARY")
        print("="*60)
        print(summary)
        print("="*60 + "\n")
        
        print("✅ Done!")
        
    except Exception as e:
        print(f"❌ Error during summarization: {e}")

if __name__ == "__main__":
    main()