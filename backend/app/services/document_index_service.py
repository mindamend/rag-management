from app.database.hana_connection import (
    get_hana_connection
)

from app.utils.constants import (
    INDEX_STATUS_PROCESSING
)


class DocumentIndexService:

    @staticmethod
    def create_document_index(
        folder_id,
        file_name,
        file_type,
        table_name,
        content_length
    ):

        conn = None
        cursor = None

        try:

            conn = get_hana_connection()

            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO DOCUMENT_INDEX
                (
                    FOLDER_ID,
                    FILE_NAME,
                    FILE_TYPE,
                    TABLE_NAME,
                    CONTENT_LENGTH,
                    INDEX_STATUS
                )
                VALUES
                (
                    ?,
                    ?,
                    ?,
                    ?,
                    ?,
                    ?
                )
                """,
                (
                    folder_id,
                    file_name,
                    file_type,
                    table_name,
                    content_length,
                    INDEX_STATUS_PROCESSING
                )
            )

            conn.commit()

            cursor.execute(
                """
                SELECT CURRENT_IDENTITY_VALUE()
                FROM DUMMY
                """
            )

            document_id = cursor.fetchone()[0]

            return document_id

        finally:

            if cursor:
                cursor.close()

            if conn:
                conn.close()

    @staticmethod
    def update_index_status(
        document_id,
        status
    ):

        conn = None
        cursor = None

        try:

            conn = get_hana_connection()

            cursor = conn.cursor()

            cursor.execute(
                """
                UPDATE DOCUMENT_INDEX
                SET INDEX_STATUS = ?
                WHERE DOCUMENT_ID = ?
                """,
                (
                    status,
                    document_id
                )
            )

            conn.commit()

        finally:

            if cursor:
                cursor.close()

            if conn:
                conn.close()