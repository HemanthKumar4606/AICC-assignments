"""
Assignment Name: Decision Tree on Paper
Description: Draw a decision tree predicting whether you should play outside.
"""

def main():
    print("\n--- Decision Tree: Play Outside or Not ---\n")

    print("                [Weather?]")
    print("               /          \\")
    print("           Sunny          Rainy")
    print("            |               |")
    print("     [Humidity?]       [Wind?]")
    print("       /     \\          /     \\")
    print("    High    Normal   Strong   Weak")
    print("     |         |        |        |")
    print("    No        Yes      No       Yes")

    print("\n--- Explanation ---")
    print("1. If weather is Sunny and humidity is High → Do NOT play.")
    print("2. If weather is Sunny and humidity is Normal → Play.")
    print("3. If weather is Rainy and wind is Strong → Do NOT play.")
    print("4. If weather is Rainy and wind is Weak → Play.")


if __name__ == "__main__":
    main()
