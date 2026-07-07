import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { authService } from '../services/api';
import './Dashboard.css';

function Dashboard() {
  const navigate = useNavigate();
  const isAdmin = authService.isAdmin();


  const handleLogout = () => {
    authService.logout();
    navigate('/login');
  };

  const analysisModules = [
    {
      title: 'Text Analysis',
      icon: '📝',
      description: 'Analyze personality, sentiment, and emotions from written text',
      path: '/text',
      color: '#667eea'
    },
    {
      title: 'Voice Analysis',
      icon: '🎤',
      description: 'Extract emotional cues and stress patterns from voice',
      path: '/audio',
      color: '#f093fb'
    },
    {
      title: 'Face Analysis',
      icon: '😊',
      description: 'Detect emotions, micro-expressions, and engagement from facial cues',
      path: '/face',
      color: '#4facfe'
    },
    {
      title: 'Behavior Analysis',
      icon: '⌨️',
      description: 'Analyze typing patterns and mouse behavior for psychological insights',
      path: '/behavior',
      color: '#43e97b'
    }
  ];

  return (
    <div className="dashboard">
      <header className="header">
        <div className="logo-section" style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <h1>🧠 Psychological Profiling System</h1>
        </div>
        <nav className="nav-links">
          <Link to="/">Dashboard</Link>
          <Link to="/history">History</Link>
          {isAdmin && <Link to="/admin">Admin</Link>}
          <button onClick={handleLogout} className="btn btn-secondary btn-sm">Logout</button>
        </nav>
      </header>

      <div className="container">
        <div className="welcome-section fade-in">
          <h2>Welcome to Your Psychological Profiling Dashboard</h2>
          <p>Choose an analysis module to begin your multimodal psychological assessment</p>
         
        </div>

        <div className="modules-grid">
          {analysisModules.map((module, index) => (
            <Link 
              to={module.path} 
              key={index}
              className="module-card fade-in"
              style={{ 
                animationDelay: `${index * 0.1}s`,
                '--module-color': module.color
              }}
            >
              <div className="module-icon">{module.icon}</div>
              <h3>{module.title}</h3>
              <p>{module.description}</p>
              <div className="module-arrow">→</div>
            </Link>
          ))}
        </div>
         <Link to="/results" className="btn btn-primary" style={{ marginBottom: '1rem' }}>
            View Your Multimodal Profile
          </Link>

        <div className="features-section">
          <div className="glass-card fade-in" style={{ animationDelay: '0.4s' }}>
            <h3>🔎 What We Analyze</h3>
            <ul>
              <li>Big Five Personality Traits (OCEAN)</li>
              <li>Emotional State & Sentiment</li>
              <li>Stress & Anxiety Levels</li>
              <li>Behavioral Patterns</li>
              <li>Social Confidence</li>
              <li>Cognitive Processing Style</li>
            </ul>
          </div>

          <div className="glass-card fade-in" style={{ animationDelay: '0.5s' }}>
            <h3>🔬 Our Technology</h3>
            <ul>
              <li>Advanced NLP & BERT Models</li>
              <li>Voice Prosody Analysis</li>
              <li>Facial Micro-Expression Detection</li>
              <li>Keystroke Dynamics</li>
              <li>Multimodal AI Fusion</li>
              <li>Explainable AI (XAI)</li>
            </ul>
          </div>

          <div className="glass-card fade-in" style={{ animationDelay: '0.6s' }}>
            <h3>📊 Get Insights On</h3>
            <ul>
              <li>Personality Profile Summary</li>
              <li>Emotional Intelligence</li>
              <li>Stress Management</li>
              <li>Communication Style</li>
              <li>Decision-Making Patterns</li>
              <li>Behavioral Stability</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
    
  );
}

export default Dashboard;
