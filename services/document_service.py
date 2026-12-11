from pathlib import Path

from docx import Document


class DocumentService:

    @staticmethod
    def read(
        filename: str,
        content: bytes
    ):

        extension = (

            Path(filename)
            .suffix
            .lower()

        )

        if extension == ".txt":

            return (

                content.decode(
                    "utf-8"
                )

            )

        raise ValueError(
            f"Unsupported file: {extension}"
        )