import React, { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Globe, Sparkles, Sprout, ArrowRight, Menu, X, User } from 'lucide-react';
import { useAuthStore } from '../../store/authStore';
import { useLanguageStore } from '../../store/languageStore';
import api from '../../api/client';

export const PublicNavbar: React.FC = () => {
  const navigate = useNavigate();
  const { user, isAuthenticated } = useAuthStore();
  const { currentLanguage } = useLanguageStore();
  const [aiMode, setAiMode] = useState<string>('Demo');
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  useEffect(() => {
    api.get('/ai/status')
      .then(res => setAiMode(res.data.mode || 'Demo'))
      .catch(() => setAiMode('Demo'));
  }, []);

  return (
    <nav className="fixed top-0 left-0 right-0 z-50 bg-[#07130D]/85 backdrop-blur-xl border-b border-emerald-500/15">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-20">
          
          {/* Logo */}
          <Link to="/" className="flex items-center space-x-3 group">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-700 flex items-center justify-center shadow-lg shadow-emerald-500/20 group-hover:scale-105 transition-transform">
              <Sprout className="w-6 h-6 text-white" />
            </div>
            <div>
              <span className="text-2xl font-black tracking-tight text-white font-display">
                RURAL<span className="text-gradient-cyan">AI</span>
              </span>
              <span className="block text-[10px] text-emerald-400 font-semibold tracking-wider uppercase -mt-1">
                Hyperlocal Business OS
              </span>
            </div>
          </Link>

          {/* Desktop Navigation Links */}
          <div className="hidden md:flex items-center space-x-8">
            <a href="#hero" className="text-sm font-medium text-slate-300 hover:text-emerald-400 transition">
              Ecosystem
            </a>
            <a href="#radar" className="text-sm font-medium text-slate-300 hover:text-emerald-400 transition">
              Economic Radar
            </a>
            <a href="#village-mode" className="text-sm font-medium text-slate-300 hover:text-emerald-400 transition">
              Village Mode
            </a>
            <a href="#morning-brief" className="text-sm font-medium text-slate-300 hover:text-emerald-400 transition">
              Morning Brief
            </a>
            <a href="#procurement" className="text-sm font-medium text-slate-300 hover:text-emerald-400 transition">
              Procurement
            </a>
          </div>

          {/* Right Action Controls */}
          <div className="hidden md:flex items-center space-x-4">
            
            {/* Language Button */}
            <Link
              to="/language"
              className="flex items-center space-x-1.5 px-3 py-1.5 rounded-lg bg-slate-900/80 border border-emerald-500/20 text-xs font-semibold text-slate-300 hover:border-emerald-400 transition"
              title="Change Language"
            >
              <Globe className="w-3.5 h-3.5 text-emerald-400" />
              <span>{currentLanguage.nativeName}</span>
            </Link>

            {/* AI Status Badge */}
            <div className="flex items-center space-x-1.5 px-2.5 py-1 rounded-full bg-cyan-950/60 border border-cyan-500/30 text-[11px] font-semibold text-cyan-300">
              <span className="w-2 h-2 rounded-full bg-cyan-400 animate-pulse" />
              <span>AI Mode: {aiMode}</span>
            </div>

            {/* User Auth Buttons */}
            {isAuthenticated && user ? (
              <Link
                to={user.role === 'INVESTOR' ? '/investor' : user.role === 'ADMIN' ? '/admin' : '/entrepreneur'}
                className="flex items-center space-x-2 px-4 py-2 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white text-xs font-bold shadow-lg shadow-emerald-900/40 transition"
              >
                <User className="w-3.5 h-3.5" />
                <span>Dashboard</span>
              </Link>
            ) : (
              <div className="flex items-center space-x-3">
                <Link
                  to="/auth"
                  className="text-xs font-bold text-slate-200 hover:text-white px-3 py-2 transition"
                >
                  Sign In
                </Link>
                <Link
                  to="/auth?mode=register"
                  className="flex items-center space-x-1.5 px-4 py-2 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white text-xs font-bold shadow-lg shadow-emerald-900/40 transition"
                >
                  <span>Get Started</span>
                  <ArrowRight className="w-3.5 h-3.5" />
                </Link>
              </div>
            )}
          </div>

          {/* Mobile menu trigger */}
          <div className="md:hidden flex items-center space-x-3">
            <Link
              to="/language"
              className="p-2 rounded-lg bg-slate-900 border border-emerald-500/20 text-slate-300 text-xs"
            >
              <Globe className="w-4 h-4 text-emerald-400" />
            </Link>
            <button
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              className="p-2 text-slate-300 hover:text-white"
            >
              {mobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
            </button>
          </div>
        </div>
      </div>

      {/* Mobile Drawer */}
      {mobileMenuOpen && (
        <div className="md:hidden bg-slate-950/95 border-b border-emerald-500/20 px-4 py-6 space-y-4">
          <a 
            href="#hero" 
            onClick={() => setMobileMenuOpen(false)}
            className="block text-sm font-medium text-slate-200 hover:text-emerald-400"
          >
            Ecosystem
          </a>
          <a 
            href="#radar" 
            onClick={() => setMobileMenuOpen(false)}
            className="block text-sm font-medium text-slate-200 hover:text-emerald-400"
          >
            Economic Radar
          </a>
          <a 
            href="#village-mode" 
            onClick={() => setMobileMenuOpen(false)}
            className="block text-sm font-medium text-slate-200 hover:text-emerald-400"
          >
            Village Mode
          </a>
          <a 
            href="#morning-brief" 
            onClick={() => setMobileMenuOpen(false)}
            className="block text-sm font-medium text-slate-200 hover:text-emerald-400"
          >
            Morning Brief
          </a>
          <div className="pt-4 border-t border-slate-800 flex flex-col space-y-3">
            <Link
              to="/auth"
              onClick={() => setMobileMenuOpen(false)}
              className="w-full text-center py-2.5 rounded-xl border border-emerald-500/30 text-sm font-bold text-white"
            >
              Sign In
            </Link>
            <Link
              to="/auth?mode=register"
              onClick={() => setMobileMenuOpen(false)}
              className="w-full text-center py-2.5 rounded-xl bg-emerald-600 text-sm font-bold text-white shadow-lg"
            >
              Get Started
            </Link>
          </div>
        </div>
      )}
    </nav>
  );
};
