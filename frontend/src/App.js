import React, { useState, useEffect } from "react";
import "./App.css";

// Dynamic API Base URL for deployment support
const API_BASE_URL = process.env.REACT_APP_API_URL || "https://federated-diabetes.onrender.com";

function App() {
  // Auth State
  const [token, setToken] = useState(localStorage.getItem("hospitalToken") || "");
  const [hospitalId, setHospitalId] = useState(localStorage.getItem("hospitalId") || "");
  const [savedUsername, setSavedUsername] = useState(localStorage.getItem("hospitalUsername") || "");
  const [authMode, setAuthMode] = useState("login"); // 'login' or 'register'
  const [authUsername, setAuthUsername] = useState("");
  const [authPassword, setAuthPassword] = useState("");
  const [authError, setAuthError] = useState("");
  const [isAuthenticating, setIsAuthenticating] = useState(false);
  const [nextHospitalId, setNextHospitalId] = useState("");
  const [showPassword, setShowPassword] = useState(false);

  useEffect(() => {
    if (authMode === "register") {
      fetch(`${API_BASE_URL}/api/next_hospital_id`)
        .then(res => res.json())
        .then(data => setNextHospitalId(data.next_hospital_id))
        .catch(err => console.error("Error fetching next ID:", err));
    }
  }, [authMode, API_BASE_URL]);

  const [patientId, setPatientId] = useState("");
  const [data, setData] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  
  // Onboarding State
  const [uploadFile, setUploadFile] = useState(null);
  const [uploadStatus, setUploadStatus] = useState("");
  const [isUploading, setIsUploading] = useState(false);

  // Clear auth when logging out
  const handleLogout = () => {
    localStorage.removeItem("hospitalToken");
    localStorage.removeItem("hospitalId");
    localStorage.removeItem("hospitalUsername");
    setToken("");
    setHospitalId("");
    setSavedUsername("");
    setData(null);
    setPatientId("");
  };

  const handleAuth = async (e) => {
    e.preventDefault();
    setAuthError("");
    setIsAuthenticating(true);

    const endpoint = authMode === "login" ? "/api/login" : "/api/register";
    
    try {
      const response = await fetch(`${API_BASE_URL}${endpoint}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username: authUsername, password: authPassword }),
      });
      
      const result = await response.json();

      if (!response.ok) {
        setAuthError(result.error || "Authentication failed");
      } else {
        if (authMode === "login") {
          localStorage.setItem("hospitalToken", result.token);
          localStorage.setItem("hospitalId", result.hospital_id);
          localStorage.setItem("hospitalUsername", result.username);
          setToken(result.token);
          setHospitalId(result.hospital_id);
          setSavedUsername(result.username);
        } else {
          // Auto switch to login
          setAuthMode("login");
          setUploadFile(null);
          setAuthError(result.message || "Registration successful! Please login.");
        }
      }
    } catch (err) {
      setAuthError("Backend server not running or connection failed.");
    } finally {
      setIsAuthenticating(false);
    }
  };

  const predict = async () => {
    if (!patientId) {
      setError("Please enter a valid Patient ID");
      return;
    }

    setLoading(true);
    setError("");
    setData(null);

    try {
      const response = await fetch(`${API_BASE_URL}/predict/${patientId}`, {
        headers: { "Authorization": `Bearer ${token}` }
      });
      const result = await response.json();

      if (result.error) {
        setError(result.error);
      } else {
        setData(result);
      }
    } catch (err) {
      setError("Backend server not running or connection failed.");
    } finally {
      setLoading(false);
    }
  };

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files.length > 0) {
      setUploadFile(e.target.files[0]);
    }
  };

  const uploadHospitalData = async () => {
    if (!uploadFile) {
      setUploadStatus("Please select a valid CSV file first.");
      return;
    }

    setIsUploading(true);
    setUploadStatus("Uploading Dataset...");

    const formData = new FormData();
    formData.append("file", uploadFile);

    try {
      const response = await fetch(`${API_BASE_URL}/api/upload_hospital_data`, {
        method: "POST",
        headers: { "Authorization": `Bearer ${token}` },
        body: formData,
      });

      const result = await response.json();

      if (response.ok) {
        setUploadStatus(`✅ ${result.message} (${result.records_added} records added)`);
        setUploadFile(null); // Clear input
      } else {
        setUploadStatus(`❌ Error: ${result.error}`);
      }
    } catch (err) {
      setUploadStatus("❌ Network error. Backend server not running.");
    } finally {
      setIsUploading(false);
    }
  };

  const getRiskColorClass = (level) => {
    if (level === "Low") return "risk-low";
    if (level === "Moderate") return "risk-moderate";
    if (level === "High") return "risk-high";
    return "risk-default";
  };

  return (
    <div className="app-container">
      <div className="mesh-background"></div>
      
      <header className="glass-header">
        <div className="title-wrapper">
          <div className="pulse-dot"></div>
          <h1>Federated AI Analytics</h1>
        </div>
        <p className="subtitle">Secure Clinical Decision Support System</p>
        {token && (
          <div className="user-profile">
            <span className="hospital-badge">ID: {hospitalId}</span>
            <span className="user-name">@{savedUsername}</span>
            <button className="logout-btn" onClick={handleLogout}>Logout</button>
          </div>
        )}
      </header>

      <main className="dashboard">
        
        {!token ? (
          <div className="auth-container fade-in">
            <div className="glass-card auth-card">
              <h2>{authMode === "login" ? "Hospital Portal Login" : "Register Node"}</h2>
              <p>Secure Federated Learning Network Access</p>
              <form onSubmit={handleAuth} className="auth-form">
                <div className="input-group-auth">
                  <label>Registration Info</label>
                  <input 
                    type="text" 
                    placeholder="Enter Hospital Username" 
                    value={authUsername}
                    onChange={(e) => setAuthUsername(e.target.value)}
                    required
                  />
                </div>
                {authMode === "register" && (
                  <div className="input-group-auth">
                    <label>Auto-assigned Hospital ID</label>
                    <input 
                      type="text" 
                      value={nextHospitalId ? `Hospital ID: ${nextHospitalId}` : "Assigning..."} 
                      disabled
                      className="disabled-input"
                    />
                  </div>
                )}
                <div className="input-group-auth password-group">
                  <label>{authMode === "login" ? "Master Key" : "Create Master Password"}</label>
                  <div className="password-input-wrapper">
                    <input 
                      type={showPassword ? "text" : "password"} 
                      placeholder="Enter Password" 
                      value={authPassword}
                      onChange={(e) => setAuthPassword(e.target.value)}
                      required
                    />
                    <button 
                      type="button" 
                      className="password-toggle" 
                      onClick={() => setShowPassword(!showPassword)}
                      aria-label={showPassword ? "Hide password" : "Show password"}
                    >
                      {showPassword ? (
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"></path><line x1="1" y1="1" x2="23" y2="23"></line></svg>
                      ) : (
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle></svg>
                      )}
                    </button>
                  </div>
                </div>
                <button className="primary-btn auth-btn" type="submit" disabled={isAuthenticating}>
                  {isAuthenticating ? "Authenticating..." : (authMode === "login" ? "Secure Login" : "Register Node")}
                </button>
              </form>
              {authError && <div className={`feedback-${authError.includes('successful') ? 'upload success' : 'error'}`}>{authError}</div>}
              <p className="auth-switch">
                {authMode === "login" ? "Not part of the network? " : "Already registered? "}
                <span onClick={() => { setAuthMode(authMode === "login" ? "register" : "login"); setAuthError(""); }}>
                  {authMode === "login" ? "Register node" : "Login here"}
                </span>
              </p>
            </div>
          </div>
        ) : (
          <>
            {/* Left Column: Actions */}
        <div className="action-column">
          
          {/* Lookup Card */}
          <div className="glass-card">
            <h2>Patient Diagnostics</h2>
            <p>Retrieve secure federated predictions.</p>
            <div className="input-group">
              <input
                type="number"
                placeholder="Enter Patient ID"
                value={patientId}
                onChange={(e) => setPatientId(e.target.value)}
                onKeyDown={(e) => e.key === 'Enter' && predict()}
              />
              <button className="primary-btn" onClick={predict} disabled={loading}>
                {loading ? "Analyzing..." : "Analyze"}
              </button>
            </div>
            {error && <div className="feedback-error">{error}</div>}
          </div>

          {/* Onboarding Card */}
          <div className="glass-card onboarding-card">
            <h2>Hospital Onboarding</h2>
            <p>Contribute to the global federated model.</p>
            <div className="upload-dropzone">
              <input
                type="file"
                id="fileInput"
                accept=".csv"
                onChange={handleFileChange}
                className="file-input"
              />
              <label htmlFor="fileInput" className="file-label">
                {uploadFile ? <span>{uploadFile.name} Selected</span> : <span>📁 Browse CSV Dataset</span>}
              </label>
              
              <button 
                className="secondary-btn" 
                onClick={uploadHospitalData} 
                disabled={!uploadFile || isUploading}
              >
                {isUploading ? "Processing..." : "Join Network (Upload Data)"}
              </button>
            </div>
            {uploadStatus && (
              <div className={`feedback-upload ${uploadStatus.includes('✅') ? 'success' : 'error'}`}>
                {uploadStatus}
              </div>
            )}
            <div className="security-badge">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>
              Standard Federated Encryption Applied
            </div>
          </div>
        </div>

        {/* Right Column: Results */}
        <div className="results-column">
          {data ? (
            <div className="glass-card results-card fade-in">
              <div className="results-header">
                <div className="patient-meta">
                  <h3>Patient Profile <span>#{data.patient_id}</span></h3>
                  <span className="age-badge">{data.patient_age} Years</span>
                </div>
                <div className={`risk-badge ${getRiskColorClass(data.risk_level)}`}>
                  {data.risk_level} Risk ({data.risk_score_percentage}%)
                </div>
              </div>

              <div className="divider"></div>

              <div className="section">
                <h4>🧠 Clinical Recommendation</h4>
                <p className="recommendation-text">{data.clinical_recommendation}</p>
              </div>

              <div className="section">
                <h4>🩺 Key Vitals</h4>
                <div className="vitals-grid">
                  {Object.entries(data.patient_profile).map(([key, value]) => {
                    // Skip technical or very long fields to keep dashboard clean
                    if (["ID", "encounter_id", "patient_nbr", "weight"].includes(key)) return null;

                    let displayValue = value;
                    if (typeof value === 'number' && !Number.isInteger(value)) {
                      displayValue = parseFloat(value).toFixed(2);
                    } else if (typeof value === 'string' && !isNaN(value) && value.trim() !== '') {
                      const num = parseFloat(value);
                      if (!Number.isInteger(num)) displayValue = num.toFixed(2);
                    }

                    return (
                      <div key={key} className="vital-item">
                        <span className="vital-label">{key.replace(/_/g, " ")}</span>
                        <span className="vital-value">{displayValue !== "" && displayValue !== null ? displayValue : "—"}</span>
                      </div>
                    )
                  })}
                </div>
              </div>

              <div className="section">
                <h4>🥗 Lifestyle Plan</h4>
                <div className="lifestyle-grid">
                  <div className="lifestyle-card">
                    <h5>Diet</h5>
                    <ul>
                      {data.lifestyle_recommendations.diet.map((item, index) => <li key={index}>{item}</li>)}
                    </ul>
                  </div>
                  <div className="lifestyle-card">
                    <h5>Exercise</h5>
                    <ul>
                      {data.lifestyle_recommendations.exercise.map((item, index) => <li key={index}>{item}</li>)}
                    </ul>
                  </div>
                  <div className="lifestyle-card">
                    <h5>Yoga</h5>
                    <ul>
                      {data.lifestyle_recommendations.yoga.map((item, index) => <li key={index}>{item}</li>)}
                    </ul>
                  </div>
                </div>
              </div>

              <div className="disclaimer-footer">
                <p><strong>Federated Note:</strong> Raw data processing complete. Server holds only encrypted weights.</p>
                <p><em>* AI insights are for clinical decision support.</em></p>
              </div>
            </div>
          ) : (
             <div className="glass-card empty-state">
               <div className="empty-icon">📊</div>
               <h3>Awaiting Query</h3>
               <p>Enter a patient ID or onboard a new dataset to begin.</p>
             </div>
          )}
        </div>
        </>
        )}

      </main>
    </div>
  );
}

export default App;