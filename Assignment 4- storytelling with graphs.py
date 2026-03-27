"""
Assignment Name: Storytelling with Graphs
Description: Create bar chart, pie chart, histogram and write a short data story explaining trends.
"""

import matplotlib.pyplot as plt


def main():
    # Sample data (you can modify if needed)
    categories = ["A", "B", "C", "D", "E"]
    values = [50, 70, 30, 90, 60]

    # Bar Chart
    plt.figure()
    plt.bar(categories, values)
    plt.title("Bar Chart - Category vs Values")
    plt.xlabel("Categories")
    plt.ylabel("Values")
    plt.show()

    # Pie Chart
    plt.figure()
    plt.pie(values, labels=categories, autopct='%1.1f%%')
    plt.title("Pie Chart - Distribution")
    plt.show()

    # Histogram
    data = [10, 20, 20, 30, 40, 40, 40, 50, 60, 70, 80, 90]
    plt.figure()
    plt.hist(data, bins=5)
    plt.title("Histogram - Data Distribution")
    plt.xlabel("Value Range")
    plt.ylabel("Frequency")
    plt.show()

    # Data Story
    print("\n--- Data Story ---")
    print("1. Category D has the highest value, indicating strong performance.")
    print("2. Category C has the lowest value, showing room for improvement.")
    print("3. The pie chart shows Category D occupies the largest share.")
    print("4. Histogram indicates most values are concentrated in mid-range.")
    print("5. Overall trend shows uneven distribution across categories.")


if __name__ == "__main__":
    main()
