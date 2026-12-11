# Knowledge Map AI - KNN Algorithm

training_data = [
    (20, "Needs Improvement"),
    (40, "Needs Improvement"),
    (50, "Needs Improvement"),
    (60, "Needs Improvement"),
    (70, "Strong"),
    (80, "Strong"),
    (90, "Strong"),
    (100, "Strong")
]


def predict_topic(correct, total):

    if total == 0:
        return "Needs Improvement"

    percentage = (correct / total) * 100

    distances = []

    for score, label in training_data:
        distance = abs(percentage - score)
        distances.append((distance, label))

    distances.sort(key=lambda item: item[0])

    nearest = distances[:3]

    strong = 0

    for distance, label in nearest:
        if label == "Strong":
            strong += 1

    if strong >= 2:
        return "Strong"
    else:
        return "Needs Improvement"
