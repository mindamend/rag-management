from app.utils.logger import logger

class UploadService:

    @staticmethod
    def upload_file(
        folder_id,
        table_name,
        file_name
    ):

        try:

            logger.info(
                f"Upload Started | Folder={folder_id} | File={file_name}"
            )

            # extraction

            # chunking

            # embeddings

            # db insert

            logger.info(
                f"Upload Completed | File={file_name}"
            )

            return {
                "success": True
            }

        except Exception as e:

            logger.exception(
                f"Upload Failed | {str(e)}"
            )

            raise