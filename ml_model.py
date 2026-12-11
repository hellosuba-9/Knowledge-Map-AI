# Knowledge Map AI - Simple Decision Tree

# Training data
training_data = [
    (2, "Needs Improvement"),
    (4, "Needs Improvement"),
    (5, "Needs Improvement"),
    (6, "Needs Improvement"),
    (7, "Strong"),
    (8, "Strong"),
    (9, "Strong"),
    (10, "Strong")
]


# Predict student performance
def predict_topic(correct, total):

    if total == 0:
        return "Needs Improvement"

    percentage = (correct / total) * 100

    if percentage >= 70:
        return "Strong"
    else:
        return "Needs Improvement"