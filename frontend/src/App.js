import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import './App.css';

// Pages
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import TextAnalysis from './pages/TextAnalysis';
import AudioAnalysis from './pages/AudioAnalysis';
import FaceAnalysis from './pages/FaceAnalysis';
import BehaviorAnalysis from './pages/BehaviorAnalysis';
import MultimodalResults from './pages/MultimodalResults';
import AdminPanel from './pages/AdminPanel';
import History from './pages/History';

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(!!localStorage.getItem('token'));

  const PrivateRoute = ({ children }) => {
    return isAuthenticated ? children : <Navigate to="/login" />;
  };

  return (
    <Router future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
      <div className="App">
        <Routes>
          <Route path="/login" element={<Login setAuth={setIsAuthenticated} />} />
          <Route path="/register" element={<Register />} />
          
          <Route path="/" element={<PrivateRoute><Dashboard /></PrivateRoute>} />
          <Route path="/text" element={<PrivateRoute><TextAnalysis /></PrivateRoute>} />
          <Route path="/audio" element={<PrivateRoute><AudioAnalysis /></PrivateRoute>} />
          <Route path="/face" element={<PrivateRoute><FaceAnalysis /></PrivateRoute>} />
          <Route path="/behavior" element={<PrivateRoute><BehaviorAnalysis /></PrivateRoute>} />
          <Route path="/results" element={<PrivateRoute><MultimodalResults /></PrivateRoute>} />
          <Route path="/history" element={<PrivateRoute><History /></PrivateRoute>} />
          <Route path="/admin" element={<PrivateRoute><AdminPanel /></PrivateRoute>} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
