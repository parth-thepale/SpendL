import axios from 'axios';
export const API_BASE=import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000/api';
export const api=axios.create({baseURL:API_BASE,headers:{'Content-Type':'application/json'}});
api.interceptors.request.use(c=>{const token=localStorage.getItem('spendl_token'); if(token)c.headers.Authorization=`Bearer ${token}`; return c;});
api.interceptors.response.use(r=>r,err=>{if(err.response?.status===401){localStorage.removeItem('spendl_token');localStorage.removeItem('spendl_user'); if(!location.pathname.startsWith('/login')&&!location.pathname.startsWith('/signup')) location.href='/login';} return Promise.reject(err);});
export const msg=(e:any)=>e?.response?.data?.detail || e?.message || 'Something went wrong.';
