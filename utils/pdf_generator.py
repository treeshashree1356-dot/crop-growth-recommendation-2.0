from io import BytesIO
from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_prediction_pdf(prediction, username):

    buffer = BytesIO()

    document = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph("<b>AgriSmart</b>", styles["Title"])
    )

    story.append(
        Paragraph("Crop Recommendation Report", styles["Heading2"])
    )

    story.append(
        Paragraph(f"<b>User :</b> {username}", styles["Normal"])
    )

    story.append(
        Paragraph(f"<b>Date :</b> {prediction['prediction_date']}", styles["Normal"])
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>Input Values</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(f"Nitrogen : {prediction['nitrogen']}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Phosphorus : {prediction['phosphorus']}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Potassium : {prediction['potassium']}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Temperature : {prediction['temperature']} °C", styles["Normal"])
    )

    story.append(
        Paragraph(f"Humidity : {prediction['humidity']} %", styles["Normal"])
    )

    story.append(
        Paragraph(f"pH : {prediction['ph']}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Rainfall : {prediction['rainfall']} mm", styles["Normal"])
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>Highly Recommended Crop</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(
            f"{prediction['best_crop']} ({prediction['best_confidence']}%)",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    story.append(
        Paragraph("<b>Other Recommended Crops</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(
            f"{prediction['second_crop']} ({prediction['second_confidence']}%)",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"{prediction['third_crop']} ({prediction['third_confidence']}%)",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"{prediction['fourth_crop']} ({prediction['fourth_confidence']}%)",
            styles["Normal"]
        )
    )

    document.build(story)

    buffer.seek(0)

    return buffer