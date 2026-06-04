from app.database.hana_connection import get_hana_connection
from app.services.embedding_service import EmbeddingService
from app.services.file_service import FileService
from app.utils.logger import logger
import os
from hdbcli.dbapi import IntegrityError


class RagService:

    @staticmethod
    def process_file(
        file_path,
        table_name,
        folder_id
    ):

        conn = None
        cursor = None

        try:

            logger.info(
                f"Starting file processing: {file_path}"
            )

            # Extract complete file content
            text = FileService.extract_text(
                file_path
            )

            if not text:
                raise Exception(
                    "No content extracted from file"
                )

            text = str(text).strip()

            if len(text) == 0:
                raise Exception(
                    "File content is empty"
                )

            logger.info(
                f"Content extracted successfully. Length={len(text)}"
            )

            # Generate single embedding for complete file
            embedding = (
                EmbeddingService.generate_embedding(
                    text
                )
            )

            vector_string = (
                "[" +
                ",".join(
                    map(str, embedding)
                ) +
                "]"
            )

            conn = get_hana_connection()

            cursor = conn.cursor()

            sql = f"""
            INSERT INTO {table_name}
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
                ?,
                ?,
                ?,
                ?,
                ?,
                TO_REAL_VECTOR(?)
            )
            """

            cursor.execute(
                sql,
                (
                    folder_id,
                    os.path.basename(file_path),
                    os.path.splitext(file_path)[1],
                    1,
                    text,
                    vector_string
                )
            )

            conn.commit()

            logger.info(
                f"File inserted successfully into {table_name}"
            )

            return {
                "status": "success",
                "file_name": os.path.basename(
                    file_path
                ),
                "table_name": table_name,
                "content_length": len(text)
            }

        except IntegrityError as e:

            if conn:
                conn.rollback()

            logger.exception(
                f"Duplicate File Error: {str(e)}"
            )

            raise Exception(
                f"File '{os.path.basename(file_path)}' already exists. Please check Existing Uploaded Files and rename your file before uploading again."
            )

        except Exception as e:

            if conn:
                conn.rollback()

            logger.exception(
                f"RAG Upload Failed: {str(e)}"
            )

            raise Exception(str(e))

        finally:

            if cursor:
                cursor.close()

            if conn:
                conn.close()

    
    @staticmethod
    def get_files_by_folder(
        table_name
    ):

        conn = None
        cursor = None

        try:

            conn = get_hana_connection()

            cursor = conn.cursor()

            sql = f"""
            SELECT
                FOLDER_ID,
                FILE_NAME,
                FILE_TYPE,
                CREATED_AT
            FROM {table_name}
            ORDER BY CREATED_AT DESC
            """

            cursor.execute(sql)

            rows = cursor.fetchall()

            result = []

            for row in rows:

                result.append({
                    "folder_id": row[0],
                    "file_name": row[1],
                    "file_type": row[2],
                    "created_at": str(row[3])
                })

            return result

        except Exception as e:

            logger.exception(
                f"File Retrieval Failed: {str(e)}"
            )

            raise Exception(str(e))

        finally:

            if cursor:
                cursor.close()

            if conn:
                conn.close()