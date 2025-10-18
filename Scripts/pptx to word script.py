from pptx import Presentation
from docx import Document

# Load PPT
ppt = Presentation("C:\\Users\\Gauthamkrishna S V\\Downloads\\SCT module 1.pptx")
doc = Document()

# Set A4 size
from docx.shared import Mm
section = doc.sections[0]
section.page_height = Mm(297)
section.page_width = Mm(210)

for slide_num, slide in enumerate(ppt.slides, start=1):
    doc.add_heading(f"Slide {slide_num}", level=1)
    for shape in slide.shapes:
        if hasattr(shape, "text") and shape.text.strip():
            doc.add_paragraph(shape.text)
    doc.add_paragraph("\n")

# Save Word file
doc.save("C:\\Users\\Gauthamkrishna S V\\OneDrive\\Documents\\PG-Notes\\Sem 1\\SCT_Module_1.docx")
print("Conversion complete!")