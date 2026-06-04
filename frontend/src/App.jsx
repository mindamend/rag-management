import { BrowserRouter, Routes, Route } from "react-router-dom";

import RagManagement from "./pages/RagManagement";
import FolderDetails from "./pages/FolderDetails";

import "./App.css";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route
          path="/"
          element={<RagManagement />}
        />

        <Route
          path="/folder/:folderName"
          element={<FolderDetails />}
        />
      </Routes>
    </BrowserRouter>
  );
}

export default App;