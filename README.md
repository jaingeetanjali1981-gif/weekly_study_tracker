Program Plan:
Track weekly study sessions (day 1-7, subject, positive minutes) using a menu loop, StudySession class, CSV storage, NumPy/Pandas analysis, and Matplotlib charts.

Run Instructions:
Open the folder in VS Code and run `py tracker.py` in the terminal. Choose 1 to add, 2 to view, 3 for summary, 4 for charts, 5 to exit.

Sample CSV (study_log.csv):
day,subject,minutes
1,Python,45
1,Math,30
2,Python,60
2,Science,40
3,Math,50
4,Python,75
4,Science,35
5,Math,45
5,Science,55
6,Python,50
3,Python,30

Test Results:

1. Valid entry: Added day 3, Python, 30 mins -> saved cleanly to study_log.csv.
2. Invalid minutes entry: Entered non-numeric/invalid minutes -> caught by try/except with clear error message.
3. Missing CSV file: Renamed study_log.csv and ran view/summary -> caught with clear file-not-found message, then restored filename.

Chart Observations:

1. Subject chart: Python has the highest total study minutes compared to Math and Science.
2. Day chart: Study minutes vary across days, showing clear peak and lighter study days.
