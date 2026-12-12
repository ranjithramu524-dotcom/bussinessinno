import { create } from 'zustand';
import api from '../api/client';
import { User, Role } from '../types';

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (email: string, password: string) => Promise<User>;
  register: (data: any) => Promise<User>;
  logout: () => void;
  fetchMe: () => Promise<User | null>;
  demoLogin: (role: Role) => Promise<User>;
}

export const useAuthStore = create<AuthState>((set, get) => ({
  user: null,
  token: localStorage.getItem('ruralai_token'),
  isAuthenticated: !!localStorage.getItem('ruralai_token'),
  isLoading: true,

  fetchMe: async () => {
    try {
      set({ isLoading: true });
      const res = await api.get('/auth/me');
      set({ user: res.data, isAuthenticated: true, isLoading: false });
      return res.data;
    } catch (err) {
      set({ user: null, isAuthenticated: false, isLoading: false });
      return null;
    }
  },

  login: async (email, password) => {
    const res = await api.post('/auth/login', { email, password });
    const { access_token, user_id, full_name, role, business_id } = res.data;
    localStorage.setItem('ruralai_token', access_token);
    
    // Construct user profile
    const user: User = {
      id: user_id,
      email,
      full_name,
      role,
      is_active: true,
      is_verified: true,
      preferred_language: 'en',
      created_at: new Date().toISOString(),
      business_id,
    };
    
    set({ user, token: access_token, isAuthenticated: true });
    return user;
  },

  register: async (registerData) => {
    const res = await api.post('/auth/register', registerData);
    const { access_token, user_id, full_name, role, business_id } = res.data;
    localStorage.setItem('ruralai_token', access_token);

    const user: User = {
      id: user_id,
      email: registerData.email,
      full_name,
      role,
      is_active: true,
      is_verified: true,
      preferred_language: 'en',
      created_at: new Date().toISOString(),
      business_id,
    };

    set({ user, token: access_token, isAuthenticated: true });
    return user;
  },

  logout: () => {
    localStorage.removeItem('ruralai_token');
    set({ user: null, token: null, isAuthenticated: false });
  },

  demoLogin: async (role: Role) => {
    let email = 'arun@ruralai.org';
    if (role === 'INVESTOR') email = 'rangarajan@kavericapital.in';
    if (role === 'ADMIN') email = 'admin@ruralai.org';
    return await get().login(email, 'RuralAI@2025');
  }
}));
