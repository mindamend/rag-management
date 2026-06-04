from openai import OpenAI
from dotenv import load_dotenv
import os
from pathlib import Path

env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=env_path)

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


class EmbeddingService:

    @staticmethod
    def _split_text(
        text: str,
        chunk_size: int = 6000
    ):
        """
        Split large document into smaller parts
        for embedding generation.
        """

        return [
            text[i:i + chunk_size]
            for i in range(
                0,
                len(text),
                chunk_size
            )
        ]

    @staticmethod
    def generate_embedding(text: str):

        text = str(text).strip()

        if not text:
            raise Exception(
                "Cannot generate embedding for empty text"
            )

        chunks = (
            EmbeddingService._split_text(
                text=text,
                chunk_size=6000
            )
        )

        embeddings = []

        model_name = os.getenv(
            "OPENAI_EMBEDDING_MODEL",
            "text-embedding-3-small"
        )

        for chunk in chunks:

            response = client.embeddings.create(
                model=model_name,
                input=chunk
            )

            embeddings.append(
                response.data[0].embedding
            )

        if len(embeddings) == 1:
            return embeddings[0]

        dimension = len(
            embeddings[0]
        )

        averaged_embedding = []

        for i in range(dimension):

            value = sum(
                emb[i]
                for emb in embeddings
            ) / len(embeddings)

            averaged_embedding.append(
                value
            )

        return averaged_embedding