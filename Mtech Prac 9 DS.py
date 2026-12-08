import re
import math
from collections import Counter

# 1. Sample messages
messages = [
    "Win a free mobile phone now",
    "Congratulations you won a cash prize",
    "Claim your free reward today",
    "Limited offer click to receive prize",
    "Meeting is scheduled at 10 AM",
    "Please submit the project report today",
    "Can we discuss the assignment tomorrow",
    "Your laboratory session starts at noon",
    "Free gift waiting click now",
    "Congratulations claim your reward",
    "Please review the research paper",
    "The seminar starts at 2 PM"
]

labels = [
    "spam", "spam", "spam", "spam",
    "normal", "normal", "normal", "normal",
    "spam", "spam", "normal", "normal"
]

# 2. Split data into training and testing sets
train_messages = messages[:9]
train_labels = labels[:9]
test_messages = messages[9:]
test_labels = labels[9:]

# 3. Convert text into words
def tokenize(text):
    return re.findall(r"\b[a-z]+\b", text.lower())

# 4. Train a simple Naive Bayes classifier
word_counts = {
    "spam": Counter(),
    "normal": Counter()
}
class_counts = Counter(train_labels)
vocabulary = set()

for message, label in zip(train_messages, train_labels):
    words = tokenize(message)
    word_counts[label].update(words)
    vocabulary.update(words)

total_words = {
    label: sum(word_counts[label].values())
    for label in class_counts
}

# 5. Predict the category of a message
def predict(message):
    words = tokenize(message)
    scores = {}

    for label in class_counts:
        score = math.log(class_counts[label] / len(train_labels))

        for word in words:
            count = word_counts[label][word]
            probability = (count + 1) / (
                total_words[label] + len(vocabulary)
            )
            score += math.log(probability)

        scores[label] = score

    return max(scores, key=scores.get)

# 6. Test the classifier
predictions = [predict(msg) for msg in test_messages]

correct = sum(
    actual == predicted
    for actual, predicted in zip(test_labels, predictions)
)

accuracy = correct / len(test_labels) * 100

print("Accuracy:", round(accuracy, 2), "%")
print("\nTest Predictions:")

for message, actual, predicted in zip(
    test_messages, test_labels, predictions
):
    print("Message:", message)
    print("Actual:", actual, "| Predicted:", predicted)
    print()

# 7. Classify new messages
new_messages = [
    "You have won a free cash reward",
    "Please attend the project meeting"
]

print("New Message Predictions:")

for message in new_messages:
    print(predict(message), "->", message)
