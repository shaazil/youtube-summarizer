from transformers import pipeline
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

GUIDE = (
    "Summarize the following YouTube video transcript clearly and concisely. "
    "Identify the main topic, key points, and important takeaways. "
    "Avoid filler and focus on what actually matters:\n\n"
)

class TextSummarizer:

    def __init__(self, model_name="facebook/bart-large-cnn"):
        
        logger.info(f"Loading summarization model: {model_name}")
        try:
            self.summarizer = pipeline(
                "summarization",
                model=model_name,
            )
            logger.info("Model loaded successfully!")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise
    
    def chunk_text(self, text, max_words = 300):
        """
        Split text into chunks of approximately max_words.
        """
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), max_words):
            chunk = " ".join(words[i:i + max_words])
            chunks.append(chunk)
        
        logger.info(f"Split text into {len(chunks)} chunks")
        return chunks
    
    def summarize_chunk(
        self, 
        chunk, 
        max_length= 130, 
        min_length = 40
    ):
        """
        Summarize a single chunk of text.
        """

        try:
            result = self.summarizer(
                GUIDE+chunk,
                max_length=max_length,
                min_length=min_length,
                do_sample=False  
            )
            return result[0]["summary_text"]
        except Exception as e:
            logger.error(f"Error summarizing chunk: {e}")
            return None
    
    def summarize_text(
        self, 
        text,
        chunk_size= 300,
        first_pass_max= 130,
        first_pass_min= 40,
        final_pass_max= 150,
        final_pass_min= 60
    ):
        """
        Summarize text with automatic chunking if needed.
        """
        if not text or not text.strip():
            logger.warning("Empty text provided")
            return "No text to summarize."
        
        chunks = self.chunk_text(text, max_words=chunk_size)
        summaries = []
        
        for idx, chunk in enumerate(chunks, 1):
            logger.info(f"Summarizing chunk {idx}/{len(chunks)}...")
            summary = self.summarize_chunk(
                chunk, 
                max_length=first_pass_max,
                min_length=first_pass_min
            )
            
            if summary:
                summaries.append(summary)
            else:
                logger.warning(f"Chunk {idx} failed to summarize, skipping")
        
        if not summaries:
            logger.error("All chunks failed to summarize")
            return "Failed to generate summary."
        
        if len(summaries) > 1:
            logger.info("Creating final summary from chunk summaries...")
            combined = " ".join(summaries)
            
            final_summary = self.summarize_chunk(
                combined,
                max_length=final_pass_max,
                min_length=final_pass_min
            )
            
            return final_summary if final_summary else summaries[0]
        
        return summaries[0]


# Simple function interface if you don't want to use the class
_summarizer_instance = None

def summarize_text(text: str) -> str:
    """
    Simple function to summarize text (loads model on first use).
    """
    global _summarizer_instance
    
    if _summarizer_instance is None:
        _summarizer_instance = TextSummarizer()
    
    return _summarizer_instance.summarize_text(text)