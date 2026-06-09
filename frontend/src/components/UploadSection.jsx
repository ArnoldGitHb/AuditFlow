import { useState, useRef } from "react";
import axios from "axios";

function UploadSection({ setResults }) {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const fileInputRef = useRef(null); // Used to clear the actual HTML input field

  const handleUpload = async () => {
    if (!file) return;

    setUploading(true);
    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await axios.post(
        "https://fluffy-space-happiness-7vw47w6rvp742v54-8000.app.github.dev/upload/",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );

      setResults(response.data);
      
      // Reset state and UI on success
      setFile(null);
      if (fileInputRef.current) fileInputRef.current.value = ""; 

    } catch (error) {
      console.error("Upload error details:", error.response || error);
      alert("Upload failed. Check if your GitHub Codespace port 8000 is set to Public.");
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="upload-section">
      <input
        type="file"
        accept=".pdf"
        ref={fileInputRef}
        onChange={(e) => setFile(e.target.files[0])}
        disabled={uploading}
      />

      <button onClick={handleUpload} disabled={!file || uploading}>
        {uploading ? "Analyzing..." : "Analyze PDF"}
      </button>
    </div>
  );
}

export default UploadSection;