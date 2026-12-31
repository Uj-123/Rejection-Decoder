
from pypdf import PdfReader
from pypdf.errors import PdfReadError


def extract_text_from_pdf(pdf_file):

    if pdf_file is None:
        raise ValueError("Please provide a PDF file.")

    try:
        reader = PdfReader(pdf_file, strict=False)

        if reader.is_encrypted:
            raise ValueError(
                "Encrypted PDFs are not supported. "
                "Please upload an unprotected PDF."
            )

        if len(reader.pages) == 0:
            raise ValueError("The PDF contains no pages.")

        extracted_text = []
        extraction_errors = []

        for page_number, page in enumerate(reader.pages, start=1):

            try:
                page_text = page.extract_text()

                if page_text and page_text.strip():
                    extracted_text.append(page_text.strip())

            except Exception as error:
                extraction_errors.append(
                    f"Page {page_number}: {str(error)}"
                )

        full_text = "\n".join(extracted_text).strip()

        if not full_text:
            if extraction_errors:
                raise ValueError(
                    "Text extraction failed. The PDF may be corrupted "
                    "or contain unsupported content."
                )

            raise ValueError(
                "No readable text found. This PDF may be scanned or "
                "image-based. OCR support is not currently available."
            )

        return full_text

    except ValueError:
        raise

    except PdfReadError as error:
        raise ValueError(
            "Invalid or corrupted PDF file. Please upload a valid PDF."
        ) from error

    except Exception as error:
        raise ValueError(
            f"Unable to read the PDF file: {error}"
        ) from error
