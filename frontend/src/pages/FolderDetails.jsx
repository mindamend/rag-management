import { useState } from "react";
import { useNavigate, useParams } from "react-router-dom";

import {
  uploadUnstructuredAll,
  uploadStructuredAll,
  uploadSapBP,
  uploadStructuredRetail,
  getUnstructuredAllFiles,
  getStructuredAllFiles,
  getSapBPFiles,
  getStructuredRetailFiles,
} from "../services/ragApi";

function FolderDetails() {
  const navigate = useNavigate();

  const { folderName } = useParams();

  const [files, setFiles] = useState([]);
  const [loading, setLoading] = useState(false);

  const [showFilesModal, setShowFilesModal] =
    useState(false);

  const [uploadedFiles, setUploadedFiles] =
    useState([]);

  const [filesLoading, setFilesLoading] =
    useState(false);

  const formattedName = folderName
    ?.split("-")
    ?.map(
      (word) =>
        word.charAt(0).toUpperCase() +
        word.slice(1)
    )
    ?.join(" ");

  const handleFileSelection = (e) => {
    const selectedFiles = Array.from(
      e.target.files
    );

    const fileList =
      selectedFiles.map((file) => ({
        file,
        name: file.name,
        status: "Pending",
      }));

    setFiles(fileList);
  };

  const uploadSingleFile = async (
    file
  ) => {
    switch (folderName) {
      case "unstructured-all":
        return await uploadUnstructuredAll(
          file
        );

      case "structured-all":
        return await uploadStructuredAll(
          file
        );

      case "sap-bp":
        return await uploadSapBP(file);

      case "structured-retail":
        return await uploadStructuredRetail(
          file
        );

      default:
        throw new Error(
          "Invalid Folder"
        );
    }
  };

  const loadUploadedFiles =
    async () => {
      try {
        setFilesLoading(true);

        let response = [];

        switch (folderName) {
          case "unstructured-all":
            response =
              await getUnstructuredAllFiles();
            break;

          case "structured-all":
            response =
              await getStructuredAllFiles();
            break;

          case "sap-bp":
            response =
              await getSapBPFiles();
            break;

          case "structured-retail":
            response =
              await getStructuredRetailFiles();
            break;

          default:
            response = [];
        }

        console.log(
          "Fetched Files:",
          response
        );
        console.log(response);
        console.log(typeof response);

        setUploadedFiles(
          response?.files || []
        );
        setShowFilesModal(true);
      } catch (error) {
        console.error(error);
      } finally {
        setFilesLoading(false);
      }
    };

  const handleUpload = async () => {
    if (files.length === 0) {
      return;
    }

    setLoading(true);

    const updatedFiles = [...files];

    for (
      let index = 0;
      index < updatedFiles.length;
      index++
    ) {
      try {
        updatedFiles[index].status =
          "Uploading";

        setFiles([...updatedFiles]);

        const response =
          await uploadSingleFile(
            updatedFiles[index].file
          );

        console.log(
          "Upload Response:",
          response
        );

        updatedFiles[index].status =
          "Success";

        setFiles([...updatedFiles]);
      } catch (error) {
          console.error(
            "Upload Error:",
            error
          );

          updatedFiles[index].status =
            "Failed";

          updatedFiles[index].errorMessage =
            error?.response?.data?.detail ||
            error?.response?.data?.message ||
            error?.message ||
            "Upload Failed";

          setFiles([...updatedFiles]);
        }
    }

    setLoading(false);
  };

  return (
    <div className="folder-page">
      <button
        className="back-btn"
        onClick={() => navigate("/")}
      >
        ← Back
      </button>

      <div className="folder-header">
        <h1>{formattedName}</h1>

        <p>
          Upload and manage files
          inside this repository.
        </p>
      </div>

      <div className="upload-card">
        <div
          style={{
            display: "flex",
            justifyContent:
              "space-between",
            alignItems: "center",
            marginBottom: "20px",
          }}
        >
          <h2>Upload Documents</h2>

          <button
            className="upload-btn"
            onClick={
              loadUploadedFiles
            }
          >
            Existing Uploaded Files
          </button>
        </div>

        <input
          type="file"
          multiple
          onChange={
            handleFileSelection
          }
        />

        <button
          className="upload-btn"
          onClick={handleUpload}
          disabled={loading}
        >
          {loading
            ? "Uploading..."
            : "Upload All Files"}
        </button>
      </div>

      <div className="coming-soon-card">
        <h2>Selected Files</h2>

        {files.length === 0 ? (
          <p>
            No files selected
          </p>
        ) : (
          <table className="file-table">
            <thead>
              <tr>
                <th>File Name</th>
                <th>Status</th>
                <th>Error Message</th>
              </tr>
            </thead>

            <tbody>
              {files.map(
                (item, index) => (
                  <tr key={index}>
                    <td>
                      {item.name}
                    </td>

                    <td>
                      <span
                        className={`status-badge ${item.status.toLowerCase()}`}
                      >
                        {item.status}
                      </span>
                    </td>
                    <td>
                      {item.errorMessage || "-"}
                    </td>
                  </tr>
                )
              )}
            </tbody>
          </table>
        )}
      </div>

      {/* Existing Uploaded Files Modal */}

      {showFilesModal && (
        <div
          className="files-modal-overlay"
        >
          <div
            className="files-modal"
          >
            <div
              style={{
                display: "flex",
                justifyContent:
                  "space-between",
                alignItems:
                  "center",
                marginBottom:
                  "20px",
              }}
            >
              <h2>
                Existing Uploaded
                Files
              </h2>

              <button
                className="upload-btn"
                onClick={() =>
                  setShowFilesModal(
                    false
                  )
                }
              >
                Close
              </button>
            </div>

            {filesLoading ? (
              <p>
                Loading files...
              </p>
            ) : uploadedFiles.length ===
              0 ? (
              <p>
                No uploaded files
                found
              </p>
            ) : (
              <div
                className="uploaded-files-grid"
              >
                {uploadedFiles.map(
                  (
                    file,
                    index
                  ) => (
                    <div
                      key={
                        index
                      }
                      className="uploaded-file-card"
                    >
                      <h3>
                        {
                          file.file_name
                        }
                      </h3>

                      <p>
                        <strong>
                          Folder:
                        </strong>{" "}
                        {
                          formattedName
                        }
                      </p>

                      <p>
                        <strong>
                          File
                          Type:
                        </strong>{" "}
                        {
                          file.file_type
                        }
                      </p>

                      <p>
                        <strong>
                          Created:
                        </strong>{" "}
                        {
                          file.created_at
                        }
                      </p>
                    </div>
                  )
                )}
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}

export default FolderDetails;