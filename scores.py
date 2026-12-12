import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import requests


def fetch_scores(url="http://localhost:8000/scores.json"):
    """Fetch student score records from the local JSON endpoint."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as exc:
        print(f"Error fetching scores from {url}: {exc}")
        return []


def calculate_average(students):
    """Return the mean score across all student records."""
    if not students:
        return 0.0
    total = sum(student["score"] for student in students)
    return total / len(students)


def plot_scores(students, average, output_path="scores.png"):
    """Generate and save a bar chart of student scores with an average line."""
    names = [student["name"] for student in students]
    scores = [student["score"] for student in students]

    plt.figure(figsize=(9, 5))
    plt.bar(names, scores, color="steelblue", label="Student Score")
    plt.axhline(
        average,
        color="crimson",
        linestyle="--",
        linewidth=2,
        label=f"Average ({average:.2f})",
    )
    plt.title("Student Test Scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.ylim(0, 100)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


if __name__ == "__main__":
    students_data = fetch_scores()
    if students_data:
        avg_score = calculate_average(students_data)
        print(f"Average score: {avg_score:.2f}")
        plot_scores(students_data, avg_score)
        print("Saved chart to scores.png")

