"""
Assignment Name: Build a Text Cleaner
Description: Remove punctuation, convert to lowercase, remove stopwords and test it.
"""

import string


def clean_text(text, stopwords):
    """Cleans the input text"""
    
    # Convert to lowercase
    text = text.lower()

    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))

    # Tokenize (split into words)
    words = text.split()

    # Remove stopwords
    cleaned_words = [word for word in words if word not in stopwords]

    return " ".join(cleaned_words)


def main():
    # Sample stopwords
    stopwords = {"is", "a", "the", "and", "to", "in", "of", "for", "on", "with"}

    # Test sentence
    sentence = "Hello! This is a simple example, to demonstrate the Text Cleaner."

    print("\n--- Original Text ---")
    print(sentence)

    cleaned = clean_text(sentence, stopwords)

    print("\n--- Cleaned Text ---")
    print(cleaned)


if __name__ == "__main__":
    main()
