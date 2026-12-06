import csv
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

FILE_NAME = "study_log.csv"
DAYS = {1: "Mon", 2: "Tue", 3: "Wed", 4: "Thu", 5: "Fri", 6: "Sat", 7: "Sun"}


class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes


def make_sample_csv():
    if not os.path.exists(FILE_NAME):
        rows = [
            ["day", "subject", "minutes"],
            [1, "Python", 45],
            [1, "Math", 30],
            [2, "Physics", 50],
            [2, "Python", 40],
            [3, "Math", 35],
            [3, "Physics", 25],
            [4, "Python", 60],
            [4, "Math", 45],
            [5, "Physics", 40],
            [5, "Python", 55],
            [6, "Math", 30],
        ]
        with open(FILE_NAME, "w", newline="") as f:
            csv.writer(f).writerows(rows)


def add_session():
    try:
        day = int(input("Day (1-7, 1=Mon): "))
        if day < 1 or day > 7:
            print("Enter a day from 1 to 7.")
            return

        subject = input("Subject: ").strip()
        if not subject:
            print("Subject cannot be empty.")
            return

        minutes = int(input("Minutes studied: "))
        if minutes <= 0:
            print("Minutes must be a positive number.")
            return

        session = StudySession(day, subject, minutes)
        file_exists = os.path.exists(FILE_NAME)
        with open(FILE_NAME, "a", newline="") as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["day", "subject", "minutes"])
            writer.writerow([session.day, session.subject, session.minutes])
        print("Saved!")
    except ValueError:
        print("Invalid input. Enter numbers for day and minutes.")


def view_sessions():
    try:
        df = pd.read_csv(FILE_NAME)
        print("\nSaved Sessions:")
        print(df.to_string(index=False))
    except FileNotFoundError:
        print("CSV file not found.")


def show_summary():
    try:
        df = pd.read_csv(FILE_NAME)
        mins = df["minutes"].to_numpy()

        print("\nSummary:")
        print("Total minutes:", np.sum(mins))
        print("Average minutes:", round(float(np.mean(mins)), 2))
        print("Longest session:", np.max(mins))

        print("\nBy Subject:")
        print(df.groupby("subject")["minutes"].sum())

        print("\nBy Day:")
        print(df.groupby("day")["minutes"].sum().sort_index())
    except FileNotFoundError:
        print("CSV file not found.")


def show_charts():
    try:
        df = pd.read_csv(FILE_NAME)

        by_subject = df.groupby("subject")["minutes"].sum()
        plt.figure(figsize=(7, 4))
        by_subject.plot(kind="bar")
        plt.title("Total Minutes by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Minutes")
        plt.tight_layout()
        plt.savefig("chart_by_subject.png")
        plt.close()

        by_day = df.groupby("day")["minutes"].sum().sort_index()
        labels = [f"{d} ({DAYS.get(d, d)})" for d in by_day.index]
        plt.figure(figsize=(7, 4))
        plt.plot(labels, by_day.values, marker="o")
        plt.title("Total Minutes by Day")
        plt.xlabel("Day")
        plt.ylabel("Minutes")
        plt.tight_layout()
        plt.savefig("chart_by_day.png")
        plt.close()

        print("Charts saved: chart_by_subject.png and chart_by_day.png")
    except FileNotFoundError:
        print("CSV file not found.")


def main():
    make_sample_csv()
    while True:
        print("\n1. Add session  2. View sessions  3. Summary  4. Charts  5. Exit")
        choice = input("Choose (1-5): ").strip()
        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            show_charts()
        elif choice == "5":
            break
        else:
            print("Choose 1 to 5.")


if __name__ == "__main__":
    main() 