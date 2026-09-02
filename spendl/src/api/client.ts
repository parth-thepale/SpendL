import axios from 'axios';

function getBaseUrl(): string {
  const envUrl = (import.meta.env.VITE_API_URL as string | undefined)?.trim();
  if (!envUrl) {
    if (import.meta.env.PROD) {
      return '/api';
    }
    return 'http://127.0.0.1:8000/api';
  }
  const clean = envUrl.replace(/\/+$/, '');
  return clean.endsWith('/api') ? clean : `${clean}/api`;
}


export const API_BASE = getBaseUrl();

export const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 30000,
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('spendl_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('spendl_token');
      localStorage.removeItem('spendl_user');
      if (
        !location.pathname.startsWith('/login') &&
        !location.pathname.startsWith('/signup') &&
        !location.pathname.startsWith('/forgot-password') &&
        !location.pathname.startsWith('/reset-password')
      ) {
        location.href = '/login';
      }
    }
    return Promise.reject(error);
  }
);

export const msg = (e: any): string => {
  if (!e) return 'Something went wrong.';

  const detail = e?.response?.data?.detail;
  if (typeof detail === 'string' && detail.trim()) {
    return detail;
  }
  if (Array.isArray(detail)) {
    return detail
      .map((item: any) => item?.msg || (typeof item === 'string' ? item : JSON.stringify(item)))
      .join(', ');
  }
  if (detail && typeof detail === 'object') {
    return detail.msg || detail.message || JSON.stringify(detail);
  }

  const message = e?.response?.data?.message || e?.message;
  if (message === 'Network Error' || e?.code === 'ERR_NETWORK') {
    return 'Cannot connect to server. Please ensure the backend is running and reachable.';
  }

  return message || 'Something went wrong. Please try again.';
};

