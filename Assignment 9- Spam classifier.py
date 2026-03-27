"""
Assignment Name: Spam Classifier Thinking
Description: Design a spam detection system: features, data needed, possible mistakes.
"""

def main():
    print("\n--- Spam Detection System Design ---\n")

    # Features
    print("1. Features (Inputs to Model):")
    print("- Presence of spam keywords (e.g., 'win', 'free', 'offer')")
    print("- Number of links in the message")
    print("- Sender email/domain")
    print("- Message length")
    print("- Use of capital letters and special characters\n")

    # Data Needed
    print("2. Data Needed:")
    print("- Collection of emails/messages labeled as 'spam' or 'not spam'")
    print("- Large and diverse dataset for better accuracy")
    print("- Real-world examples including different spam patterns\n")

    # Possible Mistakes
    print("3. Possible Mistakes:")
    print("- False Positive: Important email marked as spam")
    print("- False Negative: Spam message not detected")
    print("- Overfitting to specific keywords")
    print("- Ignoring new types of spam messages\n")

    print("--- Conclusion ---")
    print("A good spam classifier requires quality data, relevant features,")
    print("and continuous improvement to handle evolving spam patterns.")


if __name__ == "__main__":
    main()
