import React, { useState, useRef } from 'react';
import { Link } from 'react-router-dom';
import { analysisService } from '../services/api';
import './Analysis.css';

function AudioAnalysis() {
  const [audioFile, setAudioFile] = useState(null);
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [recording, setRecording] = useState(false);
  const [error, setError] = useState('');
  
  const mediaRecorderRef = useRef(null);
  const audioChunksRef = useRef([]);

  const handleFileChange = (e) => {
    setAudioFile(e.target.files[0]);
    setError('');
  };

  /* Native WAV Recording Logic to bypass backend ffmpeg requirements */
  const [audioContext, setAudioContext] = useState(null);
  const processorRef = useRef(null);
  const sourceRef = useRef(null);
  const streamRef = useRef(null);

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      streamRef.current = stream;
      
      const context = new (window.AudioContext || window.webkitAudioContext)();
      setAudioContext(context);
      
      const source = context.createMediaStreamSource(stream);
      sourceRef.current = source;
      
      // bufferSize 4096, 1 input channel, 1 output channel
      const processor = context.createScriptProcessor(4096, 1, 1);
      processorRef.current = processor;
      
      audioChunksRef.current = []; // Store Float32 buffers

      processor.onaudioprocess = (e) => {
        const channelData = e.inputBuffer.getChannelData(0);
        // Clone data because the buffer is reused
        audioChunksRef.current.push(new Float32Array(channelData));
      };

      source.connect(processor);
      processor.connect(context.destination); // Needed for Chrome to fire the event
      
      setRecording(true);
      setError('');
    } catch (err) {
      setError('Microphone access denied. Please allow microphone access.');
      console.error(err);
    }
  };

  const stopRecording = () => {
    if (recording) {
      // Disconnect audio nodes
      if (processorRef.current) {
        processorRef.current.disconnect();
        processorRef.current = null;
      }
      if (sourceRef.current) {
        sourceRef.current.disconnect();
        sourceRef.current = null;
      }
      
      // Stop stream tracks
      if (streamRef.current) {
        streamRef.current.getTracks().forEach(track => track.stop());
        streamRef.current = null;
      }

      // Close context
      if (audioContext) {
        // Encode and cleanup
        const sampleRate = audioContext.sampleRate;
        const wavBlob = exportWAV(audioChunksRef.current, sampleRate);
        const audioFile = new File([wavBlob], 'recorded_audio.wav', { type: 'audio/wav' });
        setAudioFile(audioFile);
        
        audioContext.close();
        setAudioContext(null);
      }
      
      setRecording(false);
    }
  };

  // Helper to flatten buffers and encode as WAV
  const exportWAV = (buffers, sampleRate) => {
    // 1. Flatten
    let totalLen = 0;
    for (let i = 0; i < buffers.length; i++) totalLen += buffers[i].length;
    const result = new Float32Array(totalLen);
    let offset = 0;
    for (let i = 0; i < buffers.length; i++) {
        result.set(buffers[i], offset);
        offset += buffers[i].length;
    }
    
    // 2. Encode
    const buffer = new ArrayBuffer(44 + result.length * 2);
    const view = new DataView(buffer);

    // RIFF chunk descriptor
    writeString(view, 0, 'RIFF');
    view.setUint32(4, 36 + result.length * 2, true);
    writeString(view, 8, 'WAVE');
    // fmt sub-chunk
    writeString(view, 12, 'fmt ');
    view.setUint32(16, 16, true);
    view.setUint16(20, 1, true); // PCM
    view.setUint16(22, 1, true); // Mono
    view.setUint32(24, sampleRate, true);
    view.setUint32(28, sampleRate * 2, true);
    view.setUint16(32, 2, true);
    view.setUint16(34, 16, true); // 16-bit
    // data sub-chunk
    writeString(view, 36, 'data');
    view.setUint32(40, result.length * 2, true);

    // Write PCM samples
    floatTo16BitPCM(view, 44, result);

    return new Blob([view], { type: 'audio/wav' });
  };

  const floatTo16BitPCM = (output, offset, input) => {
    for (let i = 0; i < input.length; i++, offset += 2) {
      const s = Math.max(-1, Math.min(1, input[i]));
      output.setInt16(offset, s < 0 ? s * 0x8000 : s * 0x7FFF, true);
    }
  };

  const writeString = (view, offset, string) => {
    for (let i = 0; i < string.length; i++) {
      view.setUint8(offset + i, string.charCodeAt(i));
    }
  };

  const handleAnalyze = async () => {
    if (!audioFile) {
      setError('Please select or record an audio file');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const data = await analysisService.analyzeAudio(audioFile);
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
        <h1>🎤 Voice Analysis <small style={{fontSize: '0.5em', opacity: 0.7}}></small></h1>
        <Link to="/" className="btn btn-secondary btn-sm">← Back to Dashboard</Link>
      </header>

      <div className="container">
        <div className="analysis-input-section card fade-in">
          <h2>Upload or Record Audio</h2>
          <p>Analyze voice for emotional cues, stress patterns, and prosodic features</p>

          <div className="live-capture-section">
            <h3>🔴 Live Recording</h3>
            <div className="recording-controls">
              {!recording ? (
                <button onClick={startRecording} className="btn btn-success">
                  🎙️ Start Recording
                </button>
              ) : (
                <button onClick={stopRecording} className="btn btn-danger">
                  ⏹️ Stop Recording
                </button>
              )}
              {recording && (
                <div className="recording-indicator">
                  <span className="pulse-dot"></span>
                  Recording...
                </div>
              )}
            </div>
          </div>

          <div className="divider">OR</div>

          <div className="file-upload-area">
            <input
              type="file"
              accept="audio/*"
              onChange={handleFileChange}
              id="audio-upload"
              className="file-input"
            />
            <label htmlFor="audio-upload" className="file-label">
              {audioFile ? `📁 ${audioFile.name}` : '📁 Choose Audio File'}
            </label>
          </div>

          {error && <div className="error-message">{error}</div>}

          <button 
            onClick={handleAnalyze} 
            className="btn btn-primary btn-large"
            disabled={loading || !audioFile}
          >
            {loading ? '🔄 Analyzing...' : '🚀 Analyze Audio'}
          </button>
        </div>

        {results && (
          <div className="results-section fade-in">
            <h2>Voice Analysis Results</h2>
            <div className="results-grid">
{/* Detected Emotion section removed as requested */}

              {results.prosodic_features && (
                <div className="result-card">
                  <h3>🎵 Prosodic Features</h3>
                  <div className="psycho-grid">
                    {Object.entries(results.prosodic_features)
                      .filter(([feature]) => !['zero_crossing_rate', 'spectral_centroid', 'spectral_rolloff'].includes(feature))
                      .map(([feature, value]) => (
                        <div key={feature} className="psycho-item">
                          <span className="psycho-label">
                            {feature.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
                          </span>
                          <span className="psycho-value">{value.toFixed(2)}</span>
                        </div>
                      ))}
                  </div>
                </div>
              )}

              {results.stress_anxiety && (
                <div className="result-card">
                  <h3>⚠️ Stress & Anxiety Indicators</h3>
                  <div className="stress-display">
                    <div className={`stress-level stress-${results.stress_anxiety.stress_level}`}>
                      Stress Level: {results.stress_anxiety.stress_level.toUpperCase()}
                    </div>
                    <div className="stress-score">
                      <span>Stress Score:</span>
                      <div className="score-bar">
                        <div 
                          className="score-fill" 
                          style={{ width: `${results.stress_anxiety.stress_score * 100}%` }}
                        ></div>
                      </div>
                      <strong>{(results.stress_anxiety.stress_score * 100).toFixed(0)}%</strong>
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

export default AudioAnalysis;
