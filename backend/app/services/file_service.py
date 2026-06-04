import pandas as pd
from pypdf import PdfReader
from docx import Document
from pathlib import Path


class FileService:

    @staticmethod
    def extract_text(file_path: str):

        extension = Path(file_path).suffix.lower()

        if extension == ".txt":
            return FileService._read_txt(file_path)

        elif extension == ".pdf":
            return FileService._read_pdf(file_path)

        elif extension == ".docx":
            return FileService._read_docx(file_path)

        elif extension in [".xlsx", ".xls"]:
            return FileService._read_excel(file_path)

        elif extension == ".csv":
            return FileService._read_csv(file_path)

        else:
            raise Exception(
                f"Unsupported file type: {extension}"
            )

    @staticmethod
    def _read_txt(file_path):

        with open(
            file_path,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as file:

            return file.read()

    @staticmethod
    def _read_pdf(file_path):

        text = ""

        pdf = PdfReader(file_path)

        for page_no, page in enumerate(pdf.pages, start=1):

            page_text = page.extract_text()

            if page_text:

                text += (
                    f"\n\n===== PAGE {page_no} =====\n\n"
                )

                text += page_text

        return text.strip()

    @staticmethod
    def _read_docx(file_path):

        document = Document(file_path)

        text = []

        for paragraph in document.paragraphs:

            if paragraph.text.strip():

                text.append(
                    paragraph.text.strip()
                )

        return "\n".join(text)

    @staticmethod
    def _read_excel(file_path):

        excel_file = pd.ExcelFile(file_path)

        final_text = ""

        for sheet in excel_file.sheet_names:

            df = pd.read_excel(
                file_path,
                sheet_name=sheet,
                dtype=str
            )

            df = df.fillna("")

            final_text += (
                f"\n\n========================\n"
                f"SHEET NAME : {sheet}\n"
                f"========================\n\n"
            )

            final_text += df.to_csv(
                index=False
            )

            final_text += "\n"

        return final_text.strip()

    @staticmethod
    def _read_csv(file_path):

        df = pd.read_csv(
            file_path,
            dtype=str
        )

        df = df.fillna("")

        return df.to_csv(
            index=False
        ).strip()