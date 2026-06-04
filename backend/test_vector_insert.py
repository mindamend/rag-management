from openai import OpenAI
from app.database.hana_connection import get_hana_connection
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

embedding = client.embeddings.create(
    model="text-embedding-3-small",
    input="hello world"
)

vector = embedding.data[0].embedding

vector_str = "[" + ",".join(str(x) for x in vector) + "]"

conn = get_hana_connection()
cursor = conn.cursor()

sql = f"""
INSERT INTO UNSTRUCTURED_ALL_RAG
(
    FOLDER_ID,
    FILE_NAME,
    FILE_TYPE,
    CHUNK_INDEX,
    CONTENT,
    EMBEDDING
)
VALUES
(
    1,
    'test.txt',
    'txt',
    1,
    'hello world',
    TO_REAL_VECTOR('{vector_str}')
)
"""

cursor.execute(sql)
conn.commit()

print("SUCCESS")