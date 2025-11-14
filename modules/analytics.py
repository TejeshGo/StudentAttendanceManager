import pandas as pd

def calculate_attendance(df):
    """Calculate attendance % for each student"""
    attendance_summary = df.groupby(["StudentID", "Name"])["Status"].apply(
        lambda x: (x == "Present").sum() / len(x) * 100
    ).reset_index(name="Attendance %")
    return attendance_summary


def find_defaulters(attendance_summary, threshold=75):
    """Find students with attendance below threshold"""
    return attendance_summary[attendance_summary["Attendance %"] < threshold]

