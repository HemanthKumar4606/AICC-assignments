"""
Assignment Name: KNN in Real Life
Description: Explain Netflix-like recommendations using KNN
and create a small similarity example.
"""

import math


def euclidean_distance(p1, p2):
    """Calculate distance between two points"""
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p1, p2)))


def main():
    print("\n--- KNN in Real Life (Netflix Recommendation) ---\n")

    print("Explanation:")
    print("KNN (K-Nearest Neighbors) recommends items by finding similar users.")
    print("If two users have similar watching patterns, their preferences are considered close.")
    print("Netflix uses this idea to suggest movies liked by similar users.\n")

    # Example: Users with ratings (Action, Comedy)
    users = {
        "User1": [5, 1],
        "User2": [4, 2],
        "User3": [1, 5],
        "User4": [2, 4]
    }

    target_user = [5, 2]  # New user preferences

    print("Target User Preferences (Action, Comedy):", target_user, "\n")

    # Calculate similarity (distance)
    distances = {}
    for user, features in users.items():
        dist = euclidean_distance(target_user, features)
        distances[user] = dist

    # Sort users by closest distance
    sorted_users = sorted(distances.items(), key=lambda x: x[1])

    print("--- Similar Users (Closest First) ---")
    for user, dist in sorted_users:
        print(f"{user} → Distance: {dist:.2f}")

    print("\nRecommendation:")
    print(f"Most similar user is {sorted_users[0][0]}")
    print("Recommend movies liked by this user.")


if __name__ == "__main__":
    main()
