import axios from "axios";

const API_BASE_URL = "https://rag-backend-954030357671.asia-south1.run.app/api";
// const API_BASE_URL = "http://127.0.0.1:5004/api";


// ===============================
// UNSTRUCTURED ALL
// ===============================

export const uploadUnstructuredAll = async (file) => {
  const formData = new FormData();

  formData.append("file", file);

  const response = await axios.post(
    `${API_BASE_URL}/upload/unstructured-all`,
    formData,
    {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    }
  );

  return response.data;
};

// ===============================
// STRUCTURED ALL
// ===============================

export const uploadStructuredAll = async (file) => {
  const formData = new FormData();

  formData.append("file", file);

  const response = await axios.post(
    `${API_BASE_URL}/upload/structured-all`,
    formData,
    {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    }
  );

  return response.data;
};

// ===============================
// SAP BP
// ===============================

export const uploadSapBP = async (file) => {
  const formData = new FormData();

  formData.append("file", file);

  const response = await axios.post(
    `${API_BASE_URL}/upload/sap-bp`,
    formData,
    {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    }
  );

  return response.data;
};

// ===============================
// STRUCTURED RETAIL
// ===============================

export const uploadStructuredRetail = async (file) => {
  const formData = new FormData();

  formData.append("file", file);

  const response = await axios.post(
    `${API_BASE_URL}/upload/structured-retail`,
    formData,
    {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    }
  );

  return response.data;
};


// ===============================
// GET FILES - UNSTRUCTURED ALL
// ===============================

export const getUnstructuredAllFiles =
  async () => {

    const response =
      await axios.get(
        `${API_BASE_URL}/files/unstructured-all`
      );

    return response.data;
  };


// ===============================
// GET FILES - STRUCTURED ALL
// ===============================

export const getStructuredAllFiles =
  async () => {

    const response =
      await axios.get(
        `${API_BASE_URL}/files/structured-all`
      );

    return response.data;
  };


// ===============================
// GET FILES - SAP BP
// ===============================

export const getSapBPFiles =
  async () => {

    const response =
      await axios.get(
        `${API_BASE_URL}/files/sap-bp`
      );

    return response.data;
  };


// ===============================
// GET FILES - STRUCTURED RETAIL
// ===============================

export const getStructuredRetailFiles =
  async () => {

    const response =
      await axios.get(
        `${API_BASE_URL}/files/structured-retail`
      );

    return response.data;
  };