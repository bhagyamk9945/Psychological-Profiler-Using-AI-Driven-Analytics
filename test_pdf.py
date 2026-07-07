from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def test_pdf():
    os.makedirs("static/reports", exist_ok=True)
    filename = "static/reports/test_manual.pdf"
    c = canvas.Canvas(filename, pagesize=letter)
    c.drawString(100, 750, "Test PDF Generation")
    c.save()
    print(f"PDF created at {filename}")

if __name__ == "__main__":
    test_pdf()
