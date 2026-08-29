import { api } from './client';

export const authApi = {
  login: (data: any) => api.post('/auth/login', data),
  signup: (data: any) => api.post('/auth/signup', data),
  me: () => api.get('/auth/me'),
  forgot: (data: any) => api.post('/auth/forgot-password', data),
  reset: (data: any) => api.post('/auth/reset-password', data),
};

export const dashboardApi = { get: () => api.get('/dashboard') };

export const expensesApi = {
  list: (params?: any) => api.get('/expenses', { params }),
  create: (data: any) => api.post('/expenses', data),
  get: (id: number) => api.get(`/expenses/${id}`),
  update: (id: number, data: any) => api.patch(`/expenses/${id}`, data),
  remove: (id: number) => api.delete(`/expenses/${id}`),
};

export const incomeApi = {
  list: (params?: any) => api.get('/income', { params }),
  create: (data: any) => api.post('/income', data),
  get: (id: number) => api.get(`/income/${id}`),
  update: (id: number, data: any) => api.patch(`/income/${id}`, data),
  remove: (id: number) => api.delete(`/income/${id}`),
};

export const budgetsApi = {
  list: () => api.get('/budgets'),
  get: (month: string) => api.get(`/budgets/${month}`),
  create: (data: any) => api.post('/budgets', data),
  update: (month: string, data: any) => api.patch(`/budgets/${month}`, data),
  remove: (month: string) => api.delete(`/budgets/${month}`),
};

export const analyticsApi = {
  overview: (params?: any) => api.get('/analytics/overview', { params }),
  categories: (params?: any) => api.get('/analytics/categories', { params }),
  daily: (params?: any) => api.get('/analytics/daily', { params }),
  monthly: (params?: any) => api.get('/analytics/monthly', { params }),
  budget: (month?: string) => api.get('/analytics/budget', { params: month ? { month } : undefined }),
  insights: (month?: string) => api.get('/analytics/insights', { params: month ? { month } : undefined }),
};

export const notificationsApi = {
  list: (unreadOnly = false) => api.get('/notifications', { params: unreadOnly ? { unread_only: true } : undefined }),
  unread: () => api.get('/notifications/unread-count'),
  read: (id: number) => api.patch(`/notifications/${id}/read`),
  readAll: () => api.patch('/notifications/read-all'),
  remove: (id: number) => api.delete(`/notifications/${id}`),
  removeAll: () => api.delete('/notifications'),
};

export const pattyApi = {
  conversations: () => api.get('/patty/conversations'),
  createConversation: () => api.post('/patty/conversations'),
  messages: (id: string) => api.get(`/patty/conversations/${id}`),
  send: (conversationId: string | null, message: string, file?: File | null) =>
    api.post('/patty/message', {
      conversation_id: conversationId,
      message,
      attachment_name: file?.name || null,
      attachment_type: file?.type || null,
    }),
  clear: (id: string) => api.delete(`/patty/conversations/${id}/messages`),
  remove: (id: string) => api.delete(`/patty/conversations/${id}`),
};

export const usersApi = {
  update: (data: any) => api.patch('/users/me', data),
  changePassword: (data: any) => api.post('/users/me/change-password', data),
  deleteAccount: () => api.delete('/users/me'),
};
