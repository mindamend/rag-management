import { useNavigate } from "react-router-dom";

function RagManagement() {
  const navigate = useNavigate();

  const folders = [
    {
      name: "Unstructured - All",
      route: "unstructured-all",
      icon: "📁",
    },
    {
      name: "Structured - All",
      route: "structured-all",
      icon: "📁",
    },
    {
      name: "SAP BP",
      route: "sap-bp",
      icon: "📁",
    },
    {
      name: "Structured - Retail",
      route: "structured-retail",
      icon: "📁",
    },
  ];

  return (
    <div className="rag-container">
      <div className="hero-section">
        <div className="badge">
          RAG Management
        </div>

        <h1>
          Enterprise Knowledge Repository
        </h1>

        <p>
          Organize, manage and search
          structured and unstructured
          documents across your enterprise.
        </p>
      </div>

      <div className="folder-grid">
        {folders.map((folder) => (
          <div
            key={folder.route}
            className="folder-card"
            onClick={() =>
              navigate(
                `/folder/${folder.route}`
              )
            }
          >
            <div className="folder-icon">
              {folder.icon}
            </div>

            <div className="folder-title">
              {folder.name}
            </div>

            <div className="folder-subtitle">
              Open Repository
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default RagManagement;