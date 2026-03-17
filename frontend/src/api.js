import axios from 'axios';

const api = axios.create({ baseURL: 'http://localhost:8000' });

export const searchBooks   = (q)       => api.get('/books/search', { params: { q } });
export const listBooks     = (skip, lim) => api.get('/books', { params: { skip, limit: lim } });
export const getBook       = (id)       => api.get(`/books/${id}`);
export const getRecommend  = (id, n)    => api.get(`/recommend/${id}`, { params: { n } });
export const llmRecommend  = (query, n) => api.post('/recommend/llm', { query, n });
