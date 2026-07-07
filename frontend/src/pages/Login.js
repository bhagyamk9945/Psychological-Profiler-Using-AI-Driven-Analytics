import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { authService } from '../services/api';
import './Auth.css';

function Login({ setAuth }) {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    
    // Normalize email before sending
    const normalizedEmail = email.trim().toLowerCase();

    console.log('=== LOGIN ATTEMPT START ===');
    console.log('Email:', normalizedEmail);
    console.log('API URL:', authService.LOGIN_URL);

    try {
      console.log('Calling authService.login...');
      const response = await authService.login(normalizedEmail, password);
      console.log('Login response received:', response);
      
      if (!response || !response.access_token) {
        throw new Error('Invalid response from server - no access token');
      }
      
      console.log('Token saved to localStorage');
      setAuth(true);
      setLoading(false);
      
      console.log('Redirecting to dashboard in 100ms...');
      setTimeout(() => {
        window.location.href = '/';
      }, 100);
      
    } catch (err) {
      console.error('=== LOGIN ERROR ===');
      console.error('Error object:', err);
      console.error('Error code:', err.code);
      console.error('Error response:', err.response);
      
      setLoading(false);
      
      if (err.code === "ERR_NETWORK" || err.code === "ECONNREFUSED") {
        setError('Cannot connect to server. Please ensure backend is running on port 8001.');
      } else if (err.code === "ECONNABORTED") {
        setError('Request timeout. Server is taking too long to respond.');
      } else if (err.response) {
        
        const serverMsg = err.response?.data?.detail || err.response?.data?.message;
        setError(serverMsg || `Server error: ${err.response.status}`);
      } else {
        setError(err.message || 'Login failed. Please try again.');
      }
    }
  };

  return (
    <div className="auth-container">
      <div className="auth-card fade-in">
        <div className="auth-header">
          <h1>🧠Psychological Profiling System</h1>
          <p>Welcome back! Please login to continue</p>
        </div>

        <form onSubmit={handleSubmit}>
          <div className="input-group">
            <label>Email</label>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="your@email.com"
              required
            />
          </div>

          <div className="input-group">
            <label>Password</label>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="••••••••"
              required
            />
          </div>

          {error && <div className="error-message">{error}</div>}

          <button type="submit" className="btn btn-primary btn-block" disabled={loading}>
            {loading ? 'Logging in...' : 'Login'}
          </button>
        </form>

        <div className="auth-footer">
          <p>Don't have an account? <Link to="/register">Register here</Link></p>
        </div>
      </div>
    </div>
  );
}

export default Login;
