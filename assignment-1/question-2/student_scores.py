import requests
import matplotlib.pyplot as plt
from collections import defaultdict

# API containing student grade records
API_URL = "https://databasesample.com/mock/academic-activity-insights/grades?_limit=500"


def fetch_scores():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()

    data = response.json()

    student_scores = defaultdict(list)

    for record in data:
        student_id = record["student_id"]
        score = record["grade_point"]

        student_scores[student_id].append(float(score))

    return student_scores


def process_scores():
    student_scores = fetch_scores()

    if not student_scores:
        print("No student scores found.")
        return

    # Calculate overall average score
    all_scores = [
        score
        for scores in student_scores.values()
        for score in scores
    ]

    average = sum(all_scores) / len(all_scores)

    print("Overall Average Score:", round(average, 2))

    # Calculate average score for each student
    student_names = []
    average_scores = []

    for student_id, scores in student_scores.items():
        student_names.append(f"Student {student_id}")
        average_scores.append(sum(scores) / len(scores))

    # Create bar chart
    plt.figure(figsize=(12, 6))
    plt.bar(student_names, average_scores)

    plt.title("Average Student Scores")
    plt.xlabel("Students")
    plt.ylabel("Average Grade Points")
    plt.xticks(rotation=90)

    plt.tight_layout()
    plt.savefig("student_scores.png")
    plt.show()

    print("Chart saved successfully!")


if _name_ == "_main_":
    try:
        process_scores()
    except requests.RequestException as error:
        print("API Error:", error)
    except (KeyError, TypeError, ValueError) as error:
        print("Data Error:", error)
