import React, { useState, useRef } from 'react';
import { Link } from 'react-router-dom';
import { analysisService } from '../services/api';
import './Analysis.css';

function FaceAnalysis() {
  const [imageFile, setImageFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [cameraActive, setCameraActive] = useState(false);
  const [error, setError] = useState('');
  
  const videoRef = useRef(null);
  const canvasRef = useRef(null);
  const streamRef = useRef(null);

  // Hook to handle stream attachment when video element mounts
  React.useEffect(() => {
    if (cameraActive && streamRef.current && videoRef.current) {
      videoRef.current.srcObject = streamRef.current;
    }
  }, [cameraActive]);

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    setImageFile(file);
    setError('');
    
    if (file) {
      const reader = new FileReader();
      reader.onloadend = () => {
        setPreview(reader.result);
      };
      reader.readAsDataURL(file);
    }
  };

  const startCamera = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ 
        video: { width: 640, height: 480 } 
      });
      
      streamRef.current = stream;
      setCameraActive(true);
      setError('');
    } catch (err) {
      setError('Camera access denied. Please allow camera access.');
      console.error(err);
    }
  };

  const stopCamera = () => {
    if (streamRef.current) {
      streamRef.current.getTracks().forEach(track => track.stop());
      if (videoRef.current) {
        videoRef.current.srcObject = null;
      }
      setCameraActive(false);
    }
  };

  const capturePhoto = () => {
    if (canvasRef.current && videoRef.current) {
      const canvas = canvasRef.current;
      const video = videoRef.current;
      
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      
      const context = canvas.getContext('2d');
      context.drawImage(video, 0, 0, canvas.width, canvas.height);
      
      canvas.toBlob((blob) => {
        const file = new File([blob], 'captured_photo.jpg', { type: 'image/jpeg' });
        setImageFile(file);
        setPreview(canvas.toDataURL('image/jpeg'));
        stopCamera();
      }, 'image/jpeg');
    }
  };

  const handleAnalyze = async () => {
    if (!imageFile) {
      setError('Please select or capture an image');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const data = await analysisService.analyzeFace(imageFile);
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
        <h1>😊 Face Analysis</h1>
        <Link to="/" className="btn btn-secondary btn-sm">← Back to Dashboard</Link>
      </header>

      <div className="container">
        <div className="analysis-input-section card fade-in">
          <h2>Upload Face Image or Use Webcam</h2>
          <p>Detect emotions, micro-expressions, and engagement from facial cues</p>

          <div className="live-capture-section">
            <h3>📷 Live Webcam Capture</h3>
            
            {!cameraActive ? (
              <button onClick={startCamera} className="btn btn-success">
                📹 Start Webcam
              </button>
            ) : (
              <div className="camera-controls">
                <video 
                  ref={videoRef} 
                  autoPlay 
                  playsInline
                  muted
                  className="webcam-preview"
                  onLoadedMetadata={() => console.log('Webcam metadata loaded')}
                ></video>
                <canvas ref={canvasRef} style={{ display: 'none' }}></canvas>
                <div className="camera-buttons">
                  <button onClick={capturePhoto} className="btn btn-primary">
                    📸 Capture Photo
                  </button>
                  <button onClick={stopCamera} className="btn btn-danger">
                    ⏹️ Stop Camera
                  </button>
                </div>
              </div>
            )}
          </div>

          <div className="divider">OR</div>

          <div className="file-upload-area">
            <input
              type="file"
              accept="image/*"
              onChange={handleFileChange}
              id="image-upload"
              className="file-input"
            />
            <label htmlFor="image-upload" className="file-label">
              {imageFile ? `📷 ${imageFile.name}` : '📷 Choose Image'}
            </label>
          </div>

          {preview && !cameraActive && (
            <div className="image-preview">
              <img src={preview} alt="Preview" />
            </div>
          )}

          {error && <div className="error-message">{error}</div>}

          <button 
            onClick={handleAnalyze} 
            className="btn btn-primary btn-large"
            disabled={loading || !imageFile}
          >
            {loading ? '🔄 Analyzing...' : '🚀 Analyze Face'}
          </button>
        </div>

        {results && (
          <div className="results-section fade-in">
            <h2>Facial Analysis Results</h2>
            {results.error && (
              <div className="error-message mb-4" style={{border: '1px dashed red', background: '#fff0f0'}}>
                ⚠️ <strong>Partial Analysis:</strong> {results.detail}
              </div>
            )}
            <div className="results-grid">
              <div className="result-card">
                <h3>😊 Detected Emotion</h3>
                {results.emotion && (
                  <div className="emotion-result">
                    <div className={`emotion-label ${results.emotion.confidence === 0 ? 'text-danger' : ''}`}>
                        {results.emotion.label}
                    </div>
                    {results.emotion.confidence > 0 ? (
                        <div className="confidence-score">
                        Confidence: {(results.emotion.confidence * 100).toFixed(0)}%
                        </div>
                    ) : (
                        <div className="error-message">
                            {results.emotion.reason || 'Could not detect a face. Please ensure your face is well-lit and clearly visible.'}
                        </div>
                    )}
                  </div>
                )}
              </div>

              {results.micro_expressions && (
                <div className="result-card">
                  <h3>🔬 Micro-Expressions</h3>
                  {results.micro_expressions.mode && (
                    <div className="analysis-mode-badge mb-3">
                      ⚙️ Engine: {results.micro_expressions.mode}
                    </div>
                  )}
                  {!results.micro_expressions.detected ? (
                    <div className="error-message">
                      {results.micro_expressions.reason || 'No face detected in image. Please use a clear frontal face photo.'}
                    </div>
                  ) : (
                    <div className="psycho-grid">
                      {Object.entries(results.micro_expressions.expressions || {})
                        .filter(([expr]) => !['frown_detected', 'eye_squint', 'brow_furrow'].includes(expr))
                        .map(([expr, detected]) => (
                        <div key={expr} className="psycho-item">
                          <span className="psycho-label" style={{textTransform: 'capitalize'}}>
                            {expr.replace(/_indicators/g, '').replace(/_indicator/g, '').replace(/_detected/g, '').replace(/_/g, ' ')}
                          </span>
                          <span className={`psycho-value ${detected ? 'text-success' : 'text-muted'}`}>
                            {detected ? '✓ Detected' : 'Not Detected'}
                          </span>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              )}

              {results.eye_contact && results.eye_contact.available && (
                <div className="result-card">
                  <h3>👁️ Eye Contact & Engagement</h3>
                  <div className="engagement-display">
                    <div className="engagement-score">
                      Engagement Score: {(results.eye_contact.engagement_score * 100).toFixed(0)}%
                    </div>
                    <div className="gaze-info">
                      Direct Gaze: {results.eye_contact.direct_gaze ? '✓ Yes' : '✗ No'}
                    </div>
                  </div>
                </div>
              )}

              {results.fatigue_alertness && results.fatigue_alertness.available && (
                <div className="result-card">
                  <h3>💤 Fatigue & Alertness</h3>
                  <div className="alertness-display">
                    <div className={`alertness-badge ${results.fatigue_alertness.is_alert ? 'alert' : 'tired'}`}>
                      {results.fatigue_alertness.alertness_level.toUpperCase()}
                    </div>
                    <div className="fatigue-score">
                      Fatigue Score: {(results.fatigue_alertness.fatigue_score * 100).toFixed(0)}%
                    </div>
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

export default FaceAnalysis;
