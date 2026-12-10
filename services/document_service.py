from pathlib import Path


class DocumentService:

    @staticmethod
    def load_text(
        path: str
    ) -> str:

        file = Path(
            path
        )

        return file.read_text(
            encoding="utf-8"
        )
