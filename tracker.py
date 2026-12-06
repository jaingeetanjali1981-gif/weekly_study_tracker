import csv
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CSV_FILE = "study_log.csv"
DAYS = {1: "Mon", 2: "Tue", 3: "Wed", 4: "Thu", 5: "Fri", 6: "Sat", 7: "Sun"}


class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = int(day)
        self.subject = subject.strip()
        self.minutes = int(minutes)

    def to_row(self):
        return [self.day, self.subject, self.minutes]


def load_sessions(filename=CSV_FILE):
    sessions = []
    try:
        with open(filename, mode="r", newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                sessions.append(StudySession(row["day"], row["subject"], row["minutes"]))
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")
    except (KeyError, ValueError) as e:
        print(f"Error reading '{filename}': {e}")
    return sessions


def add_session(filename=CSV_FILE):
    try:
        day = int(input("Enter day (1-7, 1=Mon): ").strip())
        if not 1 <= day <= 7:
            print("Invalid day. Enter 1 to 7.")
            return
        subject = input("Enter subject: ").strip()
        if not subject:
            print("Subject cannot be empty.")
            return
        minutes = int(input("Enter minutes studied: ").strip())
        if minutes <= 0:
            print("Minutes must be a positive whole number.")
            return

        session = StudySession(day, subject, minutes)
        file_exists = os.path.exists(filename) and os.path.getsize(filename) > 0
        with open(filename, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["day", "subject", "minutes"])
            writer.writerow(session.to_row())
        print("Session saved!")
    except ValueError:
        print("Invalid input: day and minutes must be whole numbers.")
    except OSError as e:
        print(f"File error: {e}")


def view_sessions(filename=CSV_FILE):
    sessions = load_sessions(filename)
    if not sessions:
        print("No sessions found.")
        return
    print("\n--- Saved Study Sessions ---")
    for i, s in enumerate(sessions, start=1):
        print(f"{i}. {DAYS.get(s.day, s.day)} (Day {s.day}) | {s.subject} | {s.minutes} mins")


def show_summary(filename=CSV_FILE):
    try:
        df = pd.read_csv(filename)
        if df.empty:
            print("No data in CSV.")
            return
        mins = df["minutes"].to_numpy()
        print("\n--- Summary ---")
        print(f"Total minutes: {np.sum(mins)}")
        print(f"Average per session: {np.mean(mins):.2f}")
        print(f"Longest session: {np.max(mins)}")

        print("\n--- Total Minutes by Subject ---")
        print(df.groupby("subject")["minutes"].sum().to_string())

        print("\n--- Total Minutes by Day ---")
        print(df.groupby("day")["minutes"].sum().sort_index().to_string())
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")
    except Exception as e:
        print(f"Error: {e}")


def display_charts(filename=CSV_FILE):
    try:
        df = pd.read_csv(filename)
        if df.empty:
            print("No data to plot.")
            return

        by_subject = df.groupby("subject")["minutes"].sum()
        plt.figure(figsize=(7, 4))
        plt.bar(by_subject.index, by_subject.values)
        plt.title("Total Study Minutes by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes")
        plt.tight_layout()
        plt.savefig("chart_by_subject.png")
        plt.show()

        by_day = df.groupby("day")["minutes"].sum().sort_index()
        labels = [f"{d} ({DAYS.get(d, '')})" for d in by_day.index]
        plt.figure(figsize=(7, 4))
        plt.plot(labels, by_day.values, marker="o")
        plt.title("Total Study Minutes by Day")
        plt.xlabel("Day")
        plt.ylabel("Total Minutes")
        plt.tight_layout()
        plt.savefig("chart_by_day.png")
        plt.show()
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")
    except Exception as e:
        print(f"Error: {e}")


def main():
    while True:
        print("\n1. Add a session")
        print("2. View saved sessions")
        print("3. Show summary")
        print("4. Display charts")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            break
        else:
            print("Enter 1 to 5.")


if __name__ == "__main__":
    main()