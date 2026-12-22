
from transformers import pipeline

# Load a pretrained summarization model
print("Loading AI summarization model...")

summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6"
)

print("AI model loaded successfully!")


def summarize_news(article_text):

    # Check whether input is empty
    if not article_text or not article_text.strip():
        return "No article text available."

    # Generate summary
    result = summarizer(
        article_text,
        max_length=100,
        min_length=25,
        do_sample=False,
        truncation=True
    )

    return result[0]["summary_text"]


if __name__ == "__main__":

    sample_article = """
    Artificial intelligence is transforming healthcare.
    Researchers and hospitals are increasingly using
    machine learning algorithms to analyze medical images,
    support clinical decisions, and identify potential
    diseases at earlier stages.

    AI systems can help doctors process large amounts of
    patient information and identify patterns that may
    otherwise be difficult to detect. Researchers are also
    developing new AI models for drug discovery, medical
    diagnostics, personalized medicine and biomedical
    research.

    However, experts emphasize that AI systems need
    rigorous validation, privacy protection and human
    supervision before being used in clinical settings.
    """

    summary = summarize_news(sample_article)

    print("\nORIGINAL ARTICLE:")
    print(sample_article)

    print("\nAI GENERATED SUMMARY:")
    print(summary)
