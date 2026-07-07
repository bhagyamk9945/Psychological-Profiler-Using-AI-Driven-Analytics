import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { analysisService } from '../services/api';
import { Bar } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Tooltip,
  Legend
} from 'chart.js';
import './Analysis.css';

ChartJS.register(CategoryScale, LinearScale, BarElement, Tooltip, Legend);

function TextAnalysis() {
  const [text, setText] = useState('');
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleAnalyze = async () => {
    if (!text.trim()) {
      setError('Please enter some text to analyze');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const data = await analysisService.analyzeText(text);
      setResults(data);
    } catch (err) {
      const msg = err.response?.data?.detail || 'Analysis failed. Please try again.';
      setError(msg);
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const getPersonalityChartData = () => {
    if (!results || !results.personality) return null;

    const personality = results.personality;
    const traits = ['Openness', 'Conscientiousness', 'Extraversion', 'Agreeableness', 'Neuroticism'];
    const data = traits.map(trait => personality[trait] || 0);

    return {
      labels: traits,
      datasets: [
        {
          label: 'Trait Score',
          data: data,
          backgroundColor: [
            'rgba(102, 126, 234, 0.7)', // Openness - Blueish
            'rgba(240, 147, 251, 0.7)', // Conscientiousness - Pinkish
            'rgba(79, 172, 254, 0.7)',  // Extraversion - Light Blue
            'rgba(67, 233, 123, 0.7)',  // Agreeableness - Greenish
            'rgba(245, 87, 108, 0.7)'   // Neuroticism - Reddish
          ],
          borderColor: [
            'rgba(102, 126, 234, 1)',
            'rgba(240, 147, 251, 1)',
            'rgba(79, 172, 254, 1)',
            'rgba(67, 233, 123, 1)',
            'rgba(245, 87, 108, 1)'
          ],
          borderWidth: 1,
          borderRadius: 8
        }
      ]
    };
  };



  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    scales: {
      y: {
        beginAtZero: true,
        max: 1,
        ticks: {
          stepSize: 0.2,
          callback: (value) => (value * 100).toFixed(0) + '%'
        },
        grid: {
          display: true,
          color: 'rgba(0,0,0,0.05)'
        }
      },
      x: {
        grid: {
          display: false
        }
      }
    },
    plugins: {
      legend: {
        display: false
      },
      tooltip: {
        callbacks: {
          label: (context) => `Score: ${(context.raw * 100).toFixed(0)}%`
        }
      }
    }
  };


  return (
    <div className="analysis-page">
      <header className="header">
        <h1>📝 Text Analysis</h1>
        <Link to="/" className="btn btn-secondary btn-sm">← Back to Dashboard</Link>
      </header>

      <div className="container">
        <div className="analysis-input-section card fade-in">
          <h2>Enter Your Text</h2>
          <p>Write or paste text for psychological analysis</p>

          <textarea
            value={text}
            onChange={(e) => setText(e.target.value)}
            placeholder="Type or paste your text here... (e.g., a journal entry, social media post, or essay)"
            rows="8"
            className="text-input"
          />

          <div className="word-count">
            Words: {text.split(/\s+/).filter(w => w).length} | Characters: {text.length}
          </div>

          {error && <div className="error-message">{error}</div>}

          <button 
            onClick={handleAnalyze} 
            className="btn btn-primary btn-large"
            disabled={loading}
          >
            {loading ? '🔄 Analyzing...' : '🚀 Analyze Text'}
          </button>
        </div>

        {results && (
          <div className="results-section fade-in">
            <h2>Analysis Results</h2>

            <div className="results-grid">
              {/* Personality Traits */}
              <div className="result-card">
                <h3>🧠 Big Five Personality Traits</h3>
                <div className="chart-container" style={{ height: '300px' }}>
                  {getPersonalityChartData() && (
                    <Bar 
                      key={JSON.stringify(results.personality)} 
                      data={getPersonalityChartData()} 
                      options={chartOptions} 
                    />
                  )}
                </div>

                <div className="trait-details">
                  {results.personality && Object.entries(results.personality).map(([trait, score]) => (
                    <div key={trait} className="trait-item">
                      <span className="trait-name">{trait}</span>
                      <div className="trait-bar">
                        <div 
                          className="trait-fill" 
                          style={{ width: `${score * 100}%` }}
                        ></div>
                      </div>
                      <span className="trait-score">{(score * 100).toFixed(0)}%</span>
                    </div>
                  ))}
                </div>
              </div>


              {/* Emotions */}
              {results.emotions && (
                <div className="result-card">
                  <h3>😊 Emotion Detection</h3>
                  <div className="emotion-display">
                    <div className="dominant-emotion">
                      <span>Dominant Emotion:</span>
                      <strong>{results.emotions.dominant}</strong>
                      <span className="confidence">({(results.emotions.confidence * 100).toFixed(0)}% confidence)</span>
                    </div>
                    <div className="emotion-scores">
                      {results.emotions.scores && Object.entries(results.emotions.scores).map(([emotion, score]) => (
                        <div key={emotion} className="emotion-item">
                          <span>{emotion}</span>
                          <div className="emotion-bar">
                            <div 
                              className="emotion-fill" 
                              style={{ width: `${score * 100}%` }}
                            ></div>
                          </div>
                          <span>{(score * 100).toFixed(0)}%</span>
                        </div>
                      ))}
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

export default TextAnalysis;
