import React, { useState, useEffect, useRef } from 'react';
import { Link } from 'react-router-dom';
import { analysisService } from '../services/api';
import './Analysis.css';

function BehaviorAnalysis() {
  const [typingSpeed, setTypingSpeed] = useState('');
  const [errorRate, setErrorRate] = useState('');
  const [mouseSpeed, setMouseSpeed] = useState('');
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  
  // Live tracking state
  const [liveTracking, setLiveTracking] = useState(false);
  const [liveData, setLiveData] = useState({
    typingSpeed: 0,
    errorRate: 0,
    mouseSpeed: 0,
    keystrokes: 0,
    errors: 0,
    mouseMovements: 0
  });
  
  const trackingStartTime = useRef(null);
  const lastMousePos = useRef({ x: 0, y: 0, time: 0 });
  const mouseDistances = useRef([]);
  const typingData = useRef({ keystrokes: 0, errors: 0, startTime: null });

  useEffect(() => {
    if (liveTracking) {
      trackingStartTime.current = Date.now();
      typingData.current = { keystrokes: 0, errors: 0, startTime: Date.now() };
      mouseDistances.current = [];
      
      // Add event listeners
      document.addEventListener('keydown', handleKeyPress);
      document.addEventListener('mousemove', handleMouseMove);
      
      // Update metrics every second
      const interval = setInterval(updateMetrics, 1000);
      
      return () => {
        document.removeEventListener('keydown', handleKeyPress);
        document.removeEventListener('mousemove', handleMouseMove);
        clearInterval(interval);
      };
    }
  }, [liveTracking]);

  const handleKeyPress = (e) => {
    typingData.current.keystrokes++;
    
    // Simple error detection (backspace/delete)
    if (e.key === 'Backspace' || e.key === 'Delete') {
      typingData.current.errors++;
    }
  };

  const handleMouseMove = (e) => {
    const now = Date.now();
    const { x, y, time } = lastMousePos.current;
    
    if (time > 0) {
      const distance = Math.sqrt(
        Math.pow(e.clientX - x, 2) + Math.pow(e.clientY - y, 2)
      );
      const timeDiff = (now - time) / 1000; // seconds
      
      if (timeDiff > 0) {
        const speed = distance / timeDiff;
        mouseDistances.current.push(speed);
      }
    }
    
    lastMousePos.current = { x: e.clientX, y: e.clientY, time: now };
  };

  const updateMetrics = () => {
    const elapsedMinutes = (Date.now() - typingData.current.startTime) / 60000;
    
    if (elapsedMinutes > 0) {
      const wpm = typingData.current.keystrokes / 5 / elapsedMinutes; // Assuming 5 chars per word
      const errRate = typingData.current.keystrokes > 0 
        ? (typingData.current.errors / typingData.current.keystrokes) * 100 
        : 0;
      
      const avgMouseSpeed = mouseDistances.current.length > 0
        ? mouseDistances.current.reduce((a, b) => a + b, 0) / mouseDistances.current.length
        : 0;
      
      setLiveData({
        typingSpeed: wpm.toFixed(1),
        errorRate: errRate.toFixed(1),
        mouseSpeed: avgMouseSpeed.toFixed(1),
        keystrokes: typingData.current.keystrokes,
        errors: typingData.current.errors,
        mouseMovements: mouseDistances.current.length
      });
    }
  };

  const startLiveTracking = () => {
    setLiveTracking(true);
    setError('');
  };

  const stopLiveTracking = () => {
    setLiveTracking(false);
    // Auto-fill the form with live data
    setTypingSpeed(liveData.typingSpeed);
    setErrorRate(liveData.errorRate);
    setMouseSpeed(liveData.mouseSpeed);
  };

  const handleAnalyze = async () => {
    const tSpeed = parseFloat(typingSpeed);
    const eRate = parseFloat(errorRate);
    const mSpeed = parseFloat(mouseSpeed);

    if (isNaN(tSpeed) || isNaN(eRate) || isNaN(mSpeed)) {
      setError('Please provide valid numbers for all metrics');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const data = await analysisService.analyzeBehavior({
        typing_speed: tSpeed,
        error_rate: eRate,
        mouse_speed: mSpeed
      });
      setResults(data);
    } catch (err) {
      const msg = err.response?.data?.detail || 'Analysis failed. Please try again.';
      setError(msg);
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="analysis-page">
      <header className="header">
        <h1>⌨️ Behavior Analysis</h1>
        <Link to="/" className="btn btn-secondary btn-sm">← Back to Dashboard</Link>
      </header>

      <div className="container">
        <div className="analysis-input-section card fade-in">
          <h2>Enter Behavioral Metrics or Use Live Tracking</h2>
          <p>Analyze typing patterns and mouse behavior for psychological insights</p>

          <div className="live-capture-section">
            <h3>🔴 Live Behavior Tracking</h3>
            
            {!liveTracking ? (
              <button onClick={startLiveTracking} className="btn btn-success">
                ▶️ Start Live Tracking
              </button>
            ) : (
              <div className="live-tracking-display">
                <div className="tracking-stats">
                  <div className="stat-item">
                    <span className="stat-label">Typing Speed:</span>
                    <span className="stat-value">{liveData.typingSpeed} WPM</span>
                  </div>
                  <div className="stat-item">
                    <span className="stat-label">Error Rate:</span>
                    <span className="stat-value">{liveData.errorRate}%</span>
                  </div>
                  <div className="stat-item">
                    <span className="stat-label">Mouse Speed:</span>
                    <span className="stat-value">{liveData.mouseSpeed} px/s</span>
                  </div>
                  <div className="stat-item">
                    <span className="stat-label">Keystrokes:</span>
                    <span className="stat-value">{liveData.keystrokes}</span>
                  </div>
                  <div className="stat-item">
                    <span className="stat-label">Errors:</span>
                    <span className="stat-value">{liveData.errors}</span>
                  </div>
                  <div className="stat-item">
                    <span className="stat-label">Mouse Movements:</span>
                    <span className="stat-value">{liveData.mouseMovements}</span>
                  </div>
                </div>
                
                <div className="tracking-instructions">
                  <p>✍️ Type something and move your mouse around...</p>
                  <p>The system is tracking your behavior in real-time!</p>
                </div>
                
                <button onClick={stopLiveTracking} className="btn btn-danger">
                  ⏹️ Stop Tracking & Use Data
                </button>
              </div>
            )}
          </div>

          <div className="divider">OR</div>

          <div className="input-group">
            <label>Typing Speed (WPM)</label>
            <input
              type="number"
              value={typingSpeed}
              onChange={(e) => setTypingSpeed(e.target.value)}
              placeholder="e.g., 60"
              min="0"
            />
          </div>

          <div className="input-group">
            <label>Error Rate (%)</label>
            <input
              type="number"
              value={errorRate}
              onChange={(e) => setErrorRate(e.target.value)}
              placeholder="e.g., 5"
              min="0"
              max="100"
              step="0.1"
            />
          </div>

          <div className="input-group">
            <label>Mouse Speed (pixels/sec)</label>
            <input
              type="number"
              value={mouseSpeed}
              onChange={(e) => setMouseSpeed(e.target.value)}
              placeholder="e.g., 500"
              min="0"
            />
          </div>

          {error && <div className="error-message">{error}</div>}

          <button 
            onClick={handleAnalyze} 
            className="btn btn-primary btn-large"
            disabled={loading}
          >
            {loading ? '🔄 Analyzing...' : '🚀 Analyze Behavior'}
          </button>
        </div>

        {results && results.detailed_analysis && (
          <div className="results-section fade-in">
            <h2>Behavioral Analysis Results</h2>
            <div className="results-grid">
              <div className="result-card">
                <h3>🧠 Aggregated Traits</h3>
                <div className="trait-details">
                  {Object.entries(results.detailed_analysis.aggregated_traits).map(([trait, value]) => (
                    <div key={trait} className="trait-item">
                      <span className="trait-name">{trait.replace(/_/g, ' ')}</span>
                      <div className="trait-bar">
                        <div 
                          className="trait-fill" 
                          style={{ width: `${typeof value === 'number' ? value * 100 : 50}%` }}
                        ></div>
                      </div>
                      <span className="trait-score">
                        {typeof value === 'number' ? (value * 100).toFixed(0) + '%' : value}
                      </span>
                    </div>
                  ))}
                </div>
              </div>

              {results.detailed_analysis.typing_analysis && (
                <div className="result-card">
                  <h3>⌨️ Typing Analysis</h3>
                  <div className="psycho-grid">
                    {Object.entries(results.detailed_analysis.typing_analysis.traits).map(([trait, value]) => (
                      <div key={trait} className="psycho-item">
                        <span className="psycho-label">{trait.replace(/_/g, ' ')}</span>
                        <span className="psycho-value">{(value * 100).toFixed(0)}%</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {results.detailed_analysis.mouse_analysis && (
                <div className="result-card">
                  <h3>🖱️ Mouse Behavior</h3>
                  <div className="psycho-grid">
                    {Object.entries(results.detailed_analysis.mouse_analysis.traits).map(([trait, value]) => (
                      <div key={trait} className="psycho-item">
                        <span className="psycho-label">{trait.replace(/_/g, ' ')}</span>
                        <span className="psycho-value">{(value * 100).toFixed(0)}%</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default BehaviorAnalysis;
