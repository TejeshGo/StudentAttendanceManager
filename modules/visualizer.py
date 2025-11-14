import plotly.express as px

def plot_attendance(attendance_summary):
    """Generate bar chart of student attendance %"""
    fig = px.bar(
        attendance_summary,
        x="Name",
        y="Attendance %",
        color="Attendance %",
        color_continuous_scale="viridis",
        title="Student Attendance Percentage",
    )
    fig.update_layout(
        xaxis_tickangle=-45,
        xaxis_title="Students",
        yaxis_title="Attendance %"
    )
    return fig


def plot_defaulters(defaulters):
    """Generate bar chart of defaulters (<75%)"""
    if defaulters.empty:
        return None

    fig = px.bar(
        defaulters,
        x="Name",
        y="Attendance %",
        color="Attendance %",
        color_continuous_scale="reds",
        title="⚠️ Defaulters (<75% Attendance)",
    )
    fig.update_layout(
        xaxis_tickangle=-45,
        xaxis_title="Students",
        yaxis_title="Attendance %"
    )
    return fig

