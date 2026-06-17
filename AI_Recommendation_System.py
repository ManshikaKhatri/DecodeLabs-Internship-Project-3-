# AI Recommendation System

# Dataset
items = {
    "Python Programming": ["coding", "technology", "ai"],
    "Machine Learning": ["ai", "technology", "data"],
    "Cricket": ["sports", "fitness", "outdoor"],
    "Football": ["sports", "teamwork", "fitness"],
    "Music Production": ["music", "creativity", "art"],
    "Photography": ["art", "creativity", "design"],
    "Graphic Design": ["design", "art", "creativity"],
    "Data Science": ["data", "technology", "ai"]
}

# User Input
print("Available Interests:")
print("coding, technology, ai, data, sports, fitness, outdoor, music, creativity, art, design")

user_input = input("\nEnter your interests (comma separated): ").lower()
user_interests = [interest.strip() for interest in user_input.split(",")]

# Recommendation Logic
recommendations = []

for item, tags in items.items():
    score = len(set(user_interests) & set(tags))
    if score > 0:
        recommendations.append((item, score))

# Sort by similarity score
recommendations.sort(key=lambda x: x[1], reverse=True)

# Output
print("\nRecommended Items:")
if recommendations:
    for item, score in recommendations:
        print(f"{item} (Match Score: {score})")
else:
    print("No recommendations found.")