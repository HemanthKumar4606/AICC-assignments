"""
Assignment Name: Text Challenges
Description: Collect 20 messy sentences and identify slang, emojis, typos;
explain preprocessing needed.
"""

def main():
    sentences = [
        "hey brooo wassup 😂",
        "im goin 2 clg tmrw",
        "this movie is lit 🔥",
        "cant beleive this happnd",
        "LOL that was funny 😆",
        "plz send d notes asap",
        "gud mrng have a nice day 😊",
        "i luv this song sooo much",
        "wat r u doin rn?",
        "omg this is amazng!!!",
        "brb need 2 eat",
        "thnx for ur help 🙏",
        "idk what to do 😭",
        "sm1 call me asap",
        "this is gr8 work 👍",
        "hpy bday bro 🎉",
        "c u soon",
        "noooo wayyyy 😲",
        "y r u late?",
        "okkk fineee 😒"
    ]

    print("\n--- Messy Sentences Analysis ---\n")

    for i, s in enumerate(sentences, 1):
        print(f"{i}. {s}")

    print("\n--- Issues Identified ---")
    print("1. Slang words (brooo, gud, gr8, thnx, idk)")
    print("2. Emojis (😂, 🔥, 😆, 😊, 😭, 👍, 🎉, 😲, 😒)")
    print("3. Typos (beleive, amazng, happnd)")
    print("4. Short forms (u, r, rn, sm1, asap)")
    print("5. Repeated characters (sooo, noooo, okkk)\n")

    print("--- Preprocessing Needed ---")
    print("1. Convert text to lowercase")
    print("2. Remove or convert emojis to text")
    print("3. Correct spelling mistakes")
    print("4. Expand short forms (u → you, r → are)")
    print("5. Remove extra repeated characters")
    print("6. Tokenization and stopword removal for ML models")


if __name__ == "__main__":
    main()
