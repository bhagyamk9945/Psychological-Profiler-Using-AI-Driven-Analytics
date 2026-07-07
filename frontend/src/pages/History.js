import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { reportService } from '../services/api';
import './Analysis.css';

function History() {
  const [profiles, setProfiles] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    loadHistory();
  }, []);

  const loadHistory = async () => {
    try {
      const data = await reportService.getUserHistory();
      setProfiles(data);
    } catch (err) {
      setError('Failed to load history');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleDownloadPDF = async (profileId) => {
    try {
      const blob = await reportService.generateReport(profileId);
      const url = window.URL.createObjectURL(new Blob([blob]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `report_${profileId}.pdf`);
      document.body.appendChild(link);
      link.click();
      link.parentNode.removeChild(link);
      window.URL.revokeObjectURL(url);
    } catch (err) {
      alert('Failed to generate PDF');
      console.error(err);
    }
  };

  const handleDeleteProfile = async (profileId) => {
    if (!window.confirm('Are you sure you want to delete this analysis?')) return;
    
    try {
      await reportService.deleteProfile(profileId);
      // Update local state to remove the deleted profile
      setProfiles(profiles.filter(p => p.id !== profileId));
    } catch (err) {
      alert('Failed to delete analysis');
      console.error(err);
    }
  };

  return (
    <div className="analysis-page">
      <header className="header">
        <h1>📊 Analysis History</h1>
        <Link to="/" className="btn btn-secondary btn-sm">← Back to Dashboard</Link>
      </header>

      <div className="container">
        <div className="card fade-in">
          <h2>Your Past Analyses</h2>
          
          {loading && <div className="spinner"></div>}
          {error && <div className="error-message">{error}</div>}
          
          {!loading && profiles.length === 0 && (
            <p>No analysis history yet. Start by analyzing some data!</p>
          )}

          {!loading && profiles.length > 0 && (
            <div className="history-list">
              {profiles.map((profile) => (
                <div key={profile.id} className="history-item">
                  <div className="history-info">
                    <div className="history-date">
                      {new Date(profile.created_at).toLocaleString()}
                    </div>
                    <div className="history-type">
                      {profile.text_content ? '📝 Text' : ''}
                      {profile.audio_path ? '🎤 Audio' : ''}
                      {profile.image_path ? '😊 Face' : ''}
                    </div>
                  </div>
                  <div className="history-actions">
                    <button 
                      onClick={() => handleDownloadPDF(profile.id)}
                      className="btn btn-primary btn-sm"
                    >
                      📄 Download PDF
                    </button>
                    <button 
                      onClick={() => handleDeleteProfile(profile.id)}
                      className="btn btn-danger btn-sm"
                      style={{ marginLeft: '1rem' }}
                    >
                      🗑️ Delete
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default History;
