import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Handle token refresh
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;
      try {
        const refreshToken = localStorage.getItem('refresh_token');
        const response = await axios.post(`${API_BASE_URL}/auth/token/refresh/`, {
          refresh: refreshToken,
        });
        const { access } = response.data;
        localStorage.setItem('access_token', access);
        originalRequest.headers.Authorization = `Bearer ${access}`;
        return api(originalRequest);
      } catch (err) {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        localStorage.removeItem('user');
        window.location.href = '/login';
        return Promise.reject(err);
      }
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  register: (data) => api.post('/auth/register/', data),
  login: (data) => api.post('/auth/login/', data),
  getProfile: () => api.get('/auth/profile/'),
  updateProfile: (data) => api.put('/auth/profile/update/', data),
};

// Lawyers API
export const lawyersAPI = {
  list: (params) => api.get('/lawyers/profiles/', { params }),
  search: (params) => api.get('/lawyers/profiles/search/', { params }),
  get: (id) => api.get(`/lawyers/profiles/${id}/`),
  createProfile: (data) => api.post('/lawyers/profiles/create_profile/', data),
};

// Consultations API
export const consultationsAPI = {
  list: () => api.get('/consultations/'),
  get: (id) => api.get(`/consultations/${id}/`),
  create: (data) => api.post('/consultations/', data),
  accept: (id) => api.post(`/consultations/${id}/accept/`),
  reject: (id) => api.post(`/consultations/${id}/reject/`),
  complete: (id) => api.post(`/consultations/${id}/complete/`),
  upcoming: () => api.get('/consultations/upcoming/'),
};

// Documents API
export const documentsAPI = {
  list: (consultationId) => api.get('/documents/', { params: { consultation_id: consultationId } }),
  get: (id) => api.get(`/documents/${id}/`),
  create: (formData) => api.post('/documents/', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  }),
  delete: (id) => api.delete(`/documents/${id}/`),
  download: (id) => api.get(`/documents/${id}/download/`, { responseType: 'blob' }),
};

// Payments API
export const paymentsAPI = {
  list: () => api.get('/payments/'),
  get: (id) => api.get(`/payments/${id}/`),
  create: (data) => api.post('/payments/', data),
  verify: (id) => api.post(`/payments/${id}/verify_payment/`),
};

// Chat API
export const chatAPI = {
  generateRoom: (data) => api.post('/chat/generate-room/', data),
};

export default api;

