from fastapi import (
    APIRouter,
    UploadFile,
    File
)

from pathlib import Path
import shutil

from app.database.hana_connection import get_hana_connection
from app.utils.constants import TABLE_MAPPING
from app.utils.logger import logger
from app.services.rag_service import RagService
from fastapi import HTTPException
router = APIRouter()

UPLOAD_DIR = "uploads"

Path(UPLOAD_DIR).mkdir(
    exist_ok=True
)


@router.get("/folders")
def get_folders():

    conn = get_hana_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            FOLDER_ID,
            FOLDER_NAME,
            DESCRIPTION,
            CREATED_AT
        FROM RAG_FOLDERS
        ORDER BY FOLDER_ID
    """)

    rows = cursor.fetchall()

    result = []

    for row in rows:

        result.append({
            "folder_id": row[0],
            "folder_name": row[1],
            "description": row[2],
            "created_at": str(row[3])
        })

    cursor.close()
    conn.close()

    return result


def process_upload(
    file,
    folder_id
):

    table_name = TABLE_MAPPING[
        folder_id
    ]

    file_path = (
        f"{UPLOAD_DIR}/"
        f"{file.filename}"
    )

    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    inserted_chunks = (
        RagService.process_file(
            file_path=file_path,
            table_name=table_name,
            folder_id=folder_id
        )
    )

    return {
        "status": "success",
        "folder_id": folder_id,
        "table_name": table_name,
        "file_name": file.filename,
        "chunks_inserted": inserted_chunks
    }


def get_folder_files(
    folder_id
):

    table_name = TABLE_MAPPING[
        folder_id
    ]

    files = (
        RagService.get_files_by_folder(
            table_name
        )
    )

    return {
        "status": "success",
        "folder_id": folder_id,
        "table_name": table_name,
        "total_files": len(files),
        "files": files
    }


@router.post("/upload/unstructured-all")
async def upload_unstructured_all(
    file: UploadFile = File(...)
):

    try:

        logger.info(
            f"Uploading {file.filename}"
        )

        return process_upload(
            file,
            1
        )

    except Exception as e:

        logger.exception(
            str(e)
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.post("/upload/structured-all")
async def upload_structured_all(
    file: UploadFile = File(...)
):

    try:

        return process_upload(
            file,
            2
        )

    except Exception as e:

        logger.exception(
            str(e)
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.post("/upload/sap-bp")
async def upload_sap_bp(
    file: UploadFile = File(...)
):

    try:

        return process_upload(
            file,
            3
        )

    except Exception as e:

        logger.exception(
            str(e)
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.post("/upload/structured-retail")
async def upload_structured_retail(
    file: UploadFile = File(...)
):

    try:

        return process_upload(
            file,
            4
        )

    except Exception as e:

        logger.exception(
            str(e)
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    

# ==========================================
# GET FILES - UNSTRUCTURED ALL
# ==========================================

@router.get("/files/unstructured-all")
def get_unstructured_all():

    try:

        return get_folder_files(
            1
        )

    except Exception as e:

        logger.exception(
            str(e)
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================
# GET FILES - STRUCTURED ALL
# ==========================================

@router.get("/files/structured-all")
def get_structured_all():

    try:

        return get_folder_files(
            2
        )

    except Exception as e:

        logger.exception(
            str(e)
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================
# GET FILES - SAP BP
# ==========================================

@router.get("/files/sap-bp")
def get_sap_bp():

    try:

        return get_folder_files(
            3
        )

    except Exception as e:

        logger.exception(
            str(e)
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================
# GET FILES - STRUCTURED RETAIL
# ==========================================

@router.get("/files/structured-retail")
def get_structured_retail():

    try:

        return get_folder_files(
            4
        )

    except Exception as e:

        logger.exception(
            str(e)
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )