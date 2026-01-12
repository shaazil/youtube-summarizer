# 🎥 YouTube Video Summarizer

A Python-based tool that automatically generates summaries of YouTube videos using their transcripts and AI-powered text summarization.

## ✨ Features

- 📝 Extracts transcripts from any YouTube video with captions
- 🤖 Uses BART transformer model for intelligent summarization
- 🎚️ Three summary length options: Short, Medium, Long
- ⚡ Fast local processing (no API keys needed!)
- 🧹 Automatic transcript cleaning and preprocessing
- 💻 Easy-to-use command-line interface

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/shaazil/youtube-summarizer.git
cd youtube-summarizer
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Usage

**Basic usage** (medium-length summary):
```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

**Short summary** (quick overview):
```bash
python main.py "YOUR_VIDEO_URL" --type short
```

**Long summary** (detailed):
```bash
python main.py "YOUR_VIDEO_URL" --type long
```

**For longer videos** (increase character limit):
```bash
python main.py "YOUR_VIDEO_URL" --max_chars 50000
```

## 📊 Summary Length Comparison

| Type | Word Count | Best For |
|------|-----------|----------|
| **Short** | ~60-150 | Quick overviews, news updates |
| **Medium** | ~120-250 | Balanced summaries, general use |
| **Long** | ~200-400 | Tutorials, detailed content |

## 🛠️ Project Structure

```
youtube-summarizer/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
└── src/
    ├── video_id.py        # Extract YouTube video ID from URL
    ├── transcript.py      # Fetch video transcripts
    ├── cleaner.py         # Clean and preprocess text
    └── summarizer.py      # AI-powered text summarization
```

## 🧠 How It Works

1. **Extract Video ID**: Parses the YouTube URL to get the video identifier
2. **Fetch Transcript**: Uses YouTube Transcript API to get captions
3. **Clean Text**: Removes unnecessary characters and formatting
4. **Chunk Processing**: Splits long transcripts into manageable chunks
5. **Summarize**: Uses BART model to generate intelligent summaries
6. **Merge**: Combines chunk summaries into final output

## 📦 Dependencies

- `transformers` - Hugging Face transformers library
- `torch` - PyTorch deep learning framework
- `youtube-transcript-api` - Fetch YouTube video transcripts
- Additional dependencies listed in `requirements.txt`

## ⚙️ Configuration

You can modify default settings in `main.py`:

```python
--type          # Summary length: short, medium, long (default: medium)
--max_chars     # Maximum transcript length (default: 25000)
```

## 🎯 Examples

```bash
# Summarize a tutorial video
python main.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --type long

# Quick summary of a news video
python main.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --type short

# Handle longer videos
python main.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --max_chars 50000
```

## ⚠️ Limitations

- Only works with videos that have captions/subtitles available
- Maximum recommended transcript length: 25,000 characters (configurable)
- First run will download the BART model (~1.6GB)
- Processing time: 30-60 seconds per video

## 🔮 Future Improvements

- [ ] Add GUI interface with Gradio/Streamlit
- [ ] Support for playlist summarization
- [ ] Export summaries to PDF/TXT files
- [ ] Multi-language support
- [ ] Timestamp extraction
- [ ] Video chapter generation
- [ ] Cloud API integration for longer videos

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/improvement`)
3. Make your changes
4. Commit (`git commit -am 'Add new feature'`)
5. Push (`git push origin feature/improvement`)
6. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- [Hugging Face](https://huggingface.co/) for the BART model
- [YouTube Transcript API](https://github.com/jdepoix/youtube-transcript-api) for transcript extraction
- Built as a learning project to explore NLP and transformers

## 📧 Contact

Have questions or suggestions? Feel free to open an issue or reach out!

---

⭐ If you find this project helpful, please consider giving it a star!