from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(attendance_summary, defaulters):
    """Generate PDF report and return as bytes"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    elements.append(Paragraph("📊 Student Attendance Report", styles["Title"]))
    elements.append(Spacer(1, 12))

    # Attendance Summary Table
    summary_data = [["StudentID", "Name", "Attendance %"]] + attendance_summary.values.tolist()
    summary_table = Table(summary_data, hAlign="LEFT")
    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.grey),
        ("TEXTCOLOR", (0,0), (-1,0), colors.whitesmoke),
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
        ("GRID", (0,0), (-1,-1), 0.5, colors.black),
    ]))
    elements.append(Paragraph("Attendance Summary", styles["Heading2"]))
    elements.append(summary_table)
    elements.append(Spacer(1, 20))

    # Defaulters Section
    elements.append(Paragraph("⚠️ Defaulters (<75%)", styles["Heading2"]))
    if not defaulters.empty:
        defaulter_data = [["StudentID", "Name", "Attendance %"]] + defaulters.values.tolist()
        defaulters_table = Table(defaulter_data, hAlign="LEFT")
        defaulters_table.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.red),
            ("TEXTCOLOR", (0,0), (-1,0), colors.whitesmoke),
            ("ALIGN", (0,0), (-1,-1), "CENTER"),
            ("GRID", (0,0), (-1,-1), 0.5, colors.black),
        ]))
        elements.append(defaulters_table)
    else:
        elements.append(Paragraph("✅ No defaulters. Everyone has >=75%.", styles["Normal"]))

    # Build PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer

