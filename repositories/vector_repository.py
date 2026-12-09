import pickle
from pathlib import Path

import numpy as np

from services.embedding_service import (
    EmbeddingService
)


class VectorRepository:

    INDEX_FILE = Path(
        "data/vectors/index.pkl"
    )

    @classmethod
    def load_index(cls):

        if not cls.INDEX_FILE.exists():

            return []

        with open(
            cls.INDEX_FILE,
            "rb"
        ) as f:

            return pickle.load(
                f
            )

    @classmethod
    def save_index(
        cls,
        data
    ):

        cls.INDEX_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            cls.INDEX_FILE,
            "wb"
        ) as f:

            pickle.dump(
                data,
                f
            )

    @classmethod
    def add_document(

        cls,

        artifact_id,

        artifact_type,

        text

    ):

        vector = EmbeddingService.embed(text)
        index = cls.load_index()

        for item in index:
            if item["artifact_id"] == artifact_id:
                return

        index.append({
            "artifact_id": artifact_id,
            "artifact_type": artifact_type,
            "text": text,
            "vector": vector,
        })
        cls.save_index(index)

    @classmethod
    def similarity(
        cls,
        a,
        b
    ):

        return np.dot(
            a,
            b
        ) / (

            np.linalg.norm(a)

            *

            np.linalg.norm(b)

        )

    @classmethod
    def search(
        cls,
        query,
        top_k=5
    ):

        query_vector = (

            EmbeddingService.embed(
                query
            )

        )

        index = (
            cls.load_index()
        )

        scored = []

        for doc in index:

            score = (

                cls.similarity(

                    query_vector,

                    doc["vector"]

                )

            )

            scored.append(

                (
                    score,
                    doc
                )

            )

        scored.sort(

            key=lambda x: x[0],

            reverse=True

        )

        return scored[
            :top_k
        ]