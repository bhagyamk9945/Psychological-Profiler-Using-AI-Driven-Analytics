import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { analysisService } from '../services/api';
import './Analysis.css';

function MultimodalResults() {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchResults();
  }, []);

  const fetchResults = async () => {
    try {
      const data = await analysisService.getFusionResults();
      setResults(data);
    } catch (err) {
      setError('Failed to fetch multimodal profile. Ensure you have completed at least one analysis.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="analysis-page">
      <header className="header">
        <h1>🎯 Multimodal Profile</h1>
        <Link to="/" className="btn btn-secondary btn-sm">← Back to Dashboard</Link>
      </header>

      <div className="container">
        {loading && <div className="spinner"></div>}
        {error && <div className="error-message">{error}</div>}

        {results && (
          <div className="fusion-results fade-in">
            <div className="card summary-card">
              <h2>🤖 Psychological Profile Summary</h2>
              <p className="summary-text">{results.summary}</p>
            </div>

            <div className="results-grid">
              <div className="result-card">
                <h3>🧠 Fused Personality (OCEAN)</h3>
                <div className="trait-details">
                  {Object.entries(results.personality).map(([trait, score]) => (
                    <div key={trait} className="trait-item">
                      <span className="trait-name">{trait}</span>
                      <div className="trait-bar">
                        <div className="trait-fill" style={{ width: `${score * 100}%` }}></div>
                      </div>
                      <span className="trait-score">{(score * 100).toFixed(0)}%</span>
                    </div>
                  ))}
                </div>
              </div>

              <div className="result-card">
                <h3>😊 Combined Emotional State</h3>
                <div className="emotion-result">
                  <div className="emotion-label">{results.emotions.dominant_emotion}</div>
                  <p>Confidence: {(results.emotions.confidence * 100).toFixed(0)}%</p>
                  <div className="emotion-votes">
                    {Object.entries(results.emotions.all_votes).map(([emotion, weight]) => (
                      <div key={emotion} className="vote-item">
                        <span>{emotion}</span>
                        <span>{(weight * 100).toFixed(0)}%</span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>

              <div className="result-card">
                <h3>⚠️ Global Stress Level</h3>
                <div className={`stress-level stress-${results.stress.stress_level}`}>
                  {results.stress.stress_level.toUpperCase()}
                </div>
                <div className="score-bar">
                  <div className="score-fill" style={{ width: `${results.stress.stress_score * 100}%` }}></div>
                </div>
                <p>Calculated from {results.stress.contributing_factors} modalities</p>
              </div>

              <div className="result-card">
                <h3>🎯 Assessment Quality</h3>
                <p>Modalities used: {results.modalities_used.join(', ')}</p>
                <div className="engagement-info">
                  <span>Engagement: {(results.engagement.engagement_score * 100).toFixed(0)}%</span>
                  <span>Social Confidence: {(results.social_confidence.social_confidence_score * 100).toFixed(0)}%</span>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default MultimodalResults;
