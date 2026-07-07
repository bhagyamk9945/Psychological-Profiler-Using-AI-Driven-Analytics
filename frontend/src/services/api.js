import axios from 'axios';

// FastAPI backend URL
const API_URL = 'http://localhost:8001';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// For debugging
export const LOGIN_URL = `${API_URL}/auth/login`;

// Add token to requests if available
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle unauthorized/expired token errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response && error.response.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('role');
      // Only redirect if not already on login page to avoid loops
      if (!window.location.pathname.includes('/login')) {
        window.location.href = '/login';
      }
    }
    return Promise.reject(error);
  }
);

// ================= AUTH SERVICES =================
export const authService = {
  LOGIN_URL: `${API_URL}/auth/login`,
  register: async (name, email, password) => {
    // FastAPI expects "role" optionally, defaulting to "user"
    const response = await api.post('/auth/register', {
      name,
      email,
      password,
      role: 'user' 
    });
    return response.data;
  },

  login: async (email, password) => {
    // OAuth2PasswordRequestForm expects form data, but our custom endpoint might take JSON
    // Checking backend/routers/auth.py: creates UserLogin schema? 
    // Wait, auth.py uses OAuth2PasswordRequestForm which expects x-www-form-urlencoded 'username' & 'password'
    // BUT, many FastAPIs setups let you use JSON if configured. 
    // Let's check auth.py again. 
    // Line 34: `login(form_data: OAuth2PasswordRequestForm = Depends()...)`
    // This strictly requires form data with 'username' and 'password'.
    
    // Use URLSearchParams for application/x-www-form-urlencoded
    const params = new URLSearchParams();
    params.append('username', email);
    params.append('password', password);

    const response = await api.post('/auth/login', params, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
    });

    if (response.data.access_token) {
      localStorage.setItem('token', response.data.access_token);
      // Store user info if needed
      if(response.data.role) localStorage.setItem('role', response.data.role);
    }

    return response.data;
  },

  logout: () => {
    localStorage.removeItem('token');
    localStorage.removeItem('role');
  },

  isAuthenticated: () => {
    return !!localStorage.getItem('token');
  },

  isAdmin: () => {
    return localStorage.getItem('role') === 'admin';
  }
};


// ================= ANALYSIS SERVICES =================
export const analysisService = {
  analyzeText: async (text) => {
    const formData = new FormData();
    formData.append('text', text);
    const response = await api.post('/analyze/text', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    return response.data;
  },

  analyzeAudio: async (audioFile) => {
    const formData = new FormData();
    formData.append('file', audioFile);
    const response = await api.post('/analyze/audio', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    return response.data;
  },

  analyzeFace: async (imageFile) => {
    const formData = new FormData();
    formData.append('file', imageFile);
    const response = await api.post('/analyze/face', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    return response.data;
  },

  analyzeBehavior: async (metrics) => {
    const formData = new FormData();
    formData.append('typing_speed', metrics.typing_speed);
    formData.append('error_rate', metrics.error_rate);
    formData.append('mouse_speed', metrics.mouse_speed);
    
    const response = await api.post('/analyze/behavior', formData, {
      headers: { 'Content-Type': 'multipart/form-data' } // or application/x-www-form-urlencoded
    });
    return response.data;
  },
  
  getFusionResults: async () => {
    const response = await api.get('/analyze/fusion');
    return response.data;
  }
};

// ================= ADMIN SERVICES =================
export const adminService = {
  getStats: async () => {
    const response = await api.get('/admin/stats');
    return response.data;
  },

  getAllUsers: async () => {
    const response = await api.get('/admin/users');
    return response.data;
  },
  
  exportData: async () => {
    const response = await api.get('/admin/export', { responseType: 'blob' });
    return response.data;
  }
};

// ================= REPORT SERVICES =================
export const reportService = {
  getUserHistory: async () => {
    const response = await api.get('/reports/history');
    return response.data;
  },

  generateReport: async (profileId) => {
    const response = await api.get(`/reports/generate/${profileId}`, {
      responseType: 'blob'
    });
    return response.data;
  },

  deleteProfile: async (profileId) => {
    const response = await api.delete(`/reports/${profileId}`);
    return response.data;
  }
};

export default api;