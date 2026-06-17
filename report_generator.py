from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet
import os


def generate_report(filename, analysis, resume_text):
    os.makedirs("reports", exist_ok=True)

    pdf_path = f"reports/{filename}_analysis.pdf"

    doc = SimpleDocTemplate(pdf_path)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "AI Resume Analysis Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"ATS Score: {analysis['ats_score']}/100",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1, 15))

    # Skills
    elements.append(
        Paragraph(
            "Skills Found",
            styles["Heading2"]
        )
    )

    for skill in analysis["skills_found"]:
        elements.append(
            Paragraph(
                f"• {skill}",
                styles["Normal"]
            )
        )

    elements.append(Spacer(1, 10))

    # Missing Keywords
    elements.append(
        Paragraph(
            "Missing Keywords",
            styles["Heading2"]
        )
    )

    for keyword in analysis["missing_keywords"]:
        elements.append(
            Paragraph(
                f"• {keyword}",
                styles["Normal"]
            )
        )

    elements.append(Spacer(1, 10))

    # Strengths
    elements.append(
        Paragraph(
            "Strengths",
            styles["Heading2"]
        )
    )

    for item in analysis["strengths"]:
        elements.append(
            Paragraph(
                f"• {item}",
                styles["Normal"]
            )
        )

    elements.append(Spacer(1, 10))

    # Weaknesses
    elements.append(
        Paragraph(
            "Weaknesses",
            styles["Heading2"]
        )
    )

    for item in analysis["weaknesses"]:
        elements.append(
            Paragraph(
                f"• {item}",
                styles["Normal"]
            )
        )

    elements.append(Spacer(1, 10))

    # Suggestions
    elements.append(
        Paragraph(
            "Suggestions",
            styles["Heading2"]
        )
    )

    for item in analysis["suggestions"]:
        elements.append(
            Paragraph(
                f"• {item}",
                styles["Normal"]
            )
        )

    elements.append(PageBreak())

    elements.append(
        Paragraph(
            "Extracted Resume Text",
            styles["Heading1"]
        )
    )

    elements.append(
        Paragraph(
            resume_text.replace("\n", "<br/>"),
            styles["Normal"]
        )
    )

    doc.build(elements)

    return pdf_path