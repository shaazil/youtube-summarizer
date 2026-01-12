from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound


def get_transcript(video_id, languages=("en",)):
    try:
        transcript = YouTubeTranscriptApi().fetch(
            video_id,
            languages=languages
        )

        full_text = " ".join(snippet.text for snippet in transcript.snippets)
        return full_text

    except TranscriptsDisabled:
        print("❌ Transcripts are disabled for this video.")
    except NoTranscriptFound:
        print("❌ No transcript found in requested language.")
    except Exception as e:
        print("❌ Error:", e)

    return None