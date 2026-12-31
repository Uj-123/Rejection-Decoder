
import pytest
from io import BytesIO
from pypdf import PdfWriter

from rejection_decoder.pdf_extractor import extract_text_from_pdf


def test_none_input():
    with pytest.raises(ValueError):
        extract_text_from_pdf(None)


def test_invalid_pdf():
    with pytest.raises(ValueError):
        extract_text_from_pdf(BytesIO(b"This is not a PDF"))


def test_empty_pdf():
    writer = PdfWriter()
    pdf_buffer = BytesIO()
    writer.write(pdf_buffer)
    pdf_buffer.seek(0)

    with pytest.raises(ValueError, match="no pages"):
        extract_text_from_pdf(pdf_buffer)
