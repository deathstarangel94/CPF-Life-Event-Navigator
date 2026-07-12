from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def create_pdf(advice, filename="cpf_guidance.pdf"):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>CPF Life Event Navigator</b>", styles["Title"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    # Convert markdown-like text into simple HTML
    advice = advice.replace("\n", "<br/>")

    story.append(Paragraph(advice, styles["BodyText"]))

    doc.build(story)

    return filename