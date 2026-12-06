# Weekly Study Time Tracker

A menu-driven Python program to log study sessions in `study_log.csv`, calculate summary stats with NumPy and Pandas, and save charts using Matplotlib.

## How to Run

1. Install dependencies: `pip install pandas numpy matplotlib`
2. Run the app: `python tracker.py`
3. Choose options `1` to `5` in the menu to add sessions, view records, check summaries, generate charts, or exit.

## Test Results

1. **Valid Entry:** Chose option `1`, entered day `3`, subject `Python`, and minutes `30` — saved to `study_log.csv` with confirmation message.
2. **Invalid Minutes Entry:** Chose option `1` and entered `-10` or text for minutes — rejected with a clear validation/error message without crashing.
3. **Missing CSV File:** Removed or renamed `study_log.csv` before viewing/analyzing — handled cleanly via `try/except` with a clear error message.

## Chart Observations

1. **By Subject:** Study time is concentrated most heavily in the top subject, showing where focus is highest across the week.
2. **By Day:** Total daily minutes fluctuate across days, with peak study minutes on higher-output days and lighter totals on others.
