"""
Assignment Name: ML Idea Generator
Description: Suggest ML problems in college, healthcare, shopping
and describe input → output.
"""

def main():
    ml_ideas = [
        ("College - Student Performance Prediction",
         "Input: Attendance, study hours, past marks → Output: Predicted grades"),

        ("College - Placement Prediction",
         "Input: Skills, CGPA, projects → Output: Placement probability"),

        ("Healthcare - Disease Prediction",
         "Input: Symptoms, medical history → Output: Possible disease"),

        ("Healthcare - Hospital Readmission",
         "Input: Patient records, treatment history → Output: Readmission risk"),

        ("Shopping - Product Recommendation",
         "Input: User browsing history, purchases → Output: Suggested products"),

        ("Shopping - Price Prediction",
         "Input: Demand, past prices, trends → Output: Optimal product price")
    ]

    print("\n--- ML Idea Generator ---\n")

    for i, (title, description) in enumerate(ml_ideas, start=1):
        print(f"{i}. {title}")
        print(f"   {description}\n")


if __name__ == "__main__":
    main()
