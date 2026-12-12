import React, { useState } from 'react';
import { useNavigate, useSearchParams, Link } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import { Sprout, ShieldCheck, ArrowRight, UserCheck, Sparkles, Building, Briefcase, Lock } from 'lucide-react';
import { useAuthStore } from '../store/authStore';
import { Role } from '../types';

export const AuthPage: React.FC = () => {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const initialMode = searchParams.get('mode') === 'register' ? 'register' : 'login';
  
  const [isRegister, setIsRegister] = useState<boolean>(initialMode === 'register');
  const [role, setRole] = useState<Role>('ENTREPRENEUR');
  
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [fullName, setFullName] = useState('');
  const [businessName, setBusinessName] = useState('');
  const [village, setVillage] = useState('Thanjavur');
  const [state, setState] = useState('Tamil Nadu');
  const [category, setCategory] = useState('Agriculture');
  
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  const { login, register, demoLogin } = useAuthStore();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setErrorMsg(null);
    setIsSubmitting(true);

    try {
      if (isRegister) {
        const user = await register({
          email,
          password,
          full_name: fullName,
          role,
          business_name: businessName || `${fullName}'s Business`,
          village,
          state,
          category
        });
        redirectUser(user.role);
      } else {
        const user = await login(email, password);
        redirectUser(user.role);
      }
    } catch (err: any) {
      setErrorMsg(err.response?.data?.detail || 'Authentication failed. Please check your credentials.');
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleDemoLogin = async (demoRole: Role) => {
    setErrorMsg(null);
    setIsSubmitting(true);
    try {
      const user = await demoLogin(demoRole);
      redirectUser(user.role);
    } catch (err: any) {
      setErrorMsg('Demo login failed. Ensure backend is running.');
    } finally {
      setIsSubmitting(false);
    }
  };

  const redirectUser = (userRole: Role) => {
    if (userRole === 'INVESTOR') navigate('/investor');
    else if (userRole === 'ADMIN') navigate('/admin');
    else navigate('/entrepreneur');
  };

  return (
    <div className="min-h-screen bg-[#06130D] text-earth-50 flex flex-col lg:flex-row relative overflow-hidden">
      
      {/* LEFT PANEL: Cinematic Branding & Narrative */}
      <div className="lg:w-1/2 p-8 sm:p-12 lg:p-16 flex flex-col justify-between border-b lg:border-b-0 lg:border-r border-emerald-500/15 relative bg-gradient-to-br from-[#06130D] via-[#091F15] to-[#0A261A]">
        {/* Ambient glow */}
        <div className="absolute top-1/4 left-1/4 w-80 h-80 bg-emerald-500/10 rounded-full blur-3xl pointer-events-none" />

        <div>
          <Link to="/" className="flex items-center space-x-3 mb-10 group">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-700 flex items-center justify-center shadow-lg shadow-emerald-500/20">
              <Sprout className="w-6 h-6 text-white" />
            </div>
            <div>
              <span className="text-2xl font-black text-white tracking-tight font-display">
                RURAL<span className="text-cyan-400">AI</span>
              </span>
              <span className="block text-[10px] text-emerald-400 font-semibold tracking-wider uppercase -mt-1">
                Hyperlocal Business OS
              </span>
            </div>
          </Link>

          <div className="max-w-md">
            <span className="text-xs font-bold text-emerald-400 uppercase tracking-wider bg-emerald-500/10 px-3 py-1 rounded-full border border-emerald-500/30 inline-block mb-3">
              Trusted By 20+ Village Cooperatives
            </span>
            <h1 className="text-3xl sm:text-5xl font-extrabold text-white font-display tracking-tight leading-tight">
              Powering Bharat's <br />
              <span className="text-gradient-emerald">Rural Entrepreneurs.</span>
            </h1>
            <p className="mt-4 text-slate-300 text-sm sm:text-base leading-relaxed">
              Connect your village enterprise with group procurement syndicates, bankable scheme subsidies, impact capital, and AI intelligence.
            </p>
          </div>
        </div>

        {/* Demo Login Quick Switcher */}
        <div className="mt-10 lg:mt-0 pt-8 border-t border-emerald-500/15">
          <div className="text-xs font-bold uppercase tracking-wider text-cyan-400 mb-3 flex items-center space-x-2">
            <Sparkles className="w-3.5 h-3.5" />
            <span>Instant 1-Click Evaluation Modes</span>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5">
            <button
              onClick={() => handleDemoLogin('ENTREPRENEUR')}
              disabled={isSubmitting}
              className="p-3 rounded-xl bg-slate-900/80 hover:bg-emerald-950/80 border border-emerald-500/30 text-left transition hover:border-emerald-400 group"
            >
              <div className="text-xs font-bold text-white group-hover:text-emerald-300 flex items-center justify-between">
                <span>Arun Kumar</span>
                <span className="text-[10px] bg-emerald-500/20 text-emerald-300 px-1.5 py-0.5 rounded">Active</span>
              </div>
              <div className="text-[10px] text-slate-400 mt-0.5">Entrepreneur (Thanjavur)</div>
            </button>

            <button
              onClick={() => handleDemoLogin('INVESTOR')}
              disabled={isSubmitting}
              className="p-3 rounded-xl bg-slate-900/80 hover:bg-pink-950/80 border border-pink-500/30 text-left transition hover:border-pink-400 group"
            >
              <div className="text-xs font-bold text-white group-hover:text-pink-300 flex items-center justify-between">
                <span>Rangarajan S</span>
                <span className="text-[10px] bg-pink-500/20 text-pink-300 px-1.5 py-0.5 rounded">₹50L</span>
              </div>
              <div className="text-[10px] text-slate-400 mt-0.5">Kaveri Rural Fund</div>
            </button>

            <button
              onClick={() => handleDemoLogin('ADMIN')}
              disabled={isSubmitting}
              className="p-3 rounded-xl bg-slate-900/80 hover:bg-cyan-950/80 border border-cyan-500/30 text-left transition hover:border-cyan-400 group"
            >
              <div className="text-xs font-bold text-white group-hover:text-cyan-300 flex items-center justify-between">
                <span>Dr. Meenakshi</span>
                <span className="text-[10px] bg-cyan-500/20 text-cyan-300 px-1.5 py-0.5 rounded">Admin</span>
              </div>
              <div className="text-[10px] text-slate-400 mt-0.5">AI Audit & Verification</div>
            </button>
          </div>
        </div>
      </div>

      {/* RIGHT PANEL: Modern Authentication Form */}
      <div className="lg:w-1/2 p-8 sm:p-12 lg:p-16 flex items-center justify-center bg-[#07130D]">
        <div className="w-full max-w-md">
          
          {/* Toggle Login vs Register */}
          <div className="flex bg-slate-900/90 p-1 rounded-2xl border border-emerald-500/20 mb-8">
            <button
              type="button"
              onClick={() => { setIsRegister(false); setErrorMsg(null); }}
              className={`flex-1 py-2.5 rounded-xl text-xs font-bold transition-all ${
                !isRegister ? 'bg-emerald-600 text-white shadow-md' : 'text-slate-400 hover:text-white'
              }`}
            >
              Sign In
            </button>
            <button
              type="button"
              onClick={() => { setIsRegister(true); setErrorMsg(null); }}
              className={`flex-1 py-2.5 rounded-xl text-xs font-bold transition-all ${
                isRegister ? 'bg-emerald-600 text-white shadow-md' : 'text-slate-400 hover:text-white'
              }`}
            >
              Create Account
            </button>
          </div>

          {errorMsg && (
            <div className="mb-6 p-3.5 rounded-xl bg-red-950/60 border border-red-500/40 text-red-300 text-xs">
              {errorMsg}
            </div>
          )}

          <form onSubmit={handleSubmit} className="space-y-4">
            {isRegister && (
              <>
                {/* Role Selector */}
                <div>
                  <label className="block text-xs font-semibold text-slate-300 mb-1.5">Account Role</label>
                  <div className="grid grid-cols-3 gap-2">
                    {(['ENTREPRENEUR', 'INVESTOR', 'ADMIN'] as Role[]).map((r) => (
                      <button
                        key={r}
                        type="button"
                        onClick={() => setRole(r)}
                        className={`py-2 px-2 rounded-xl text-xs font-bold border transition ${
                          role === r
                            ? 'bg-emerald-950/70 border-emerald-400 text-emerald-300'
                            : 'bg-slate-900 border-slate-800 text-slate-400'
                        }`}
                      >
                        {r === 'ENTREPRENEUR' ? 'Entrepreneur' : r === 'INVESTOR' ? 'Investor' : 'Admin'}
                      </button>
                    ))}
                  </div>
                </div>

                <div>
                  <label className="block text-xs font-semibold text-slate-300 mb-1">Full Name</label>
                  <input
                    type="text"
                    required
                    value={fullName}
                    onChange={(e) => setFullName(e.target.value)}
                    placeholder="e.g. Arun Kumar"
                    className="w-full bg-slate-900 border border-emerald-500/20 rounded-xl px-4 py-2.5 text-sm text-white focus:outline-none focus:border-emerald-400"
                  />
                </div>

                {role === 'ENTREPRENEUR' && (
                  <div className="grid grid-cols-2 gap-3">
                    <div>
                      <label className="block text-xs font-semibold text-slate-300 mb-1">Village / Town</label>
                      <input
                        type="text"
                        value={village}
                        onChange={(e) => setVillage(e.target.value)}
                        className="w-full bg-slate-900 border border-emerald-500/20 rounded-xl px-3 py-2 text-xs text-white"
                      />
                    </div>
                    <div>
                      <label className="block text-xs font-semibold text-slate-300 mb-1">Category</label>
                      <select
                        value={category}
                        onChange={(e) => setCategory(e.target.value)}
                        className="w-full bg-slate-900 border border-emerald-500/20 rounded-xl px-3 py-2 text-xs text-white"
                      >
                        <option value="Agriculture">Agriculture</option>
                        <option value="Dairy">Dairy</option>
                        <option value="Fisheries">Fisheries</option>
                        <option value="Handicrafts">Handicrafts</option>
                        <option value="Food Processing">Food Processing</option>
                        <option value="Textile">Textile</option>
                        <option value="Organic Farming">Organic Farming</option>
                      </select>
                    </div>
                  </div>
                )}
              </>
            )}

            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-1">Email Address</label>
              <input
                type="email"
                required
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="name@village.in"
                className="w-full bg-slate-900 border border-emerald-500/20 rounded-xl px-4 py-2.5 text-sm text-white focus:outline-none focus:border-emerald-400"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-1">Password</label>
              <input
                type="password"
                required
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••••"
                className="w-full bg-slate-900 border border-emerald-500/20 rounded-xl px-4 py-2.5 text-sm text-white focus:outline-none focus:border-emerald-400"
              />
            </div>

            <button
              type="submit"
              disabled={isSubmitting}
              className="w-full py-3.5 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white font-bold text-sm shadow-xl shadow-emerald-950 flex items-center justify-center space-x-2 transition mt-6 disabled:opacity-50"
            >
              <span>{isRegister ? 'Register Enterprise' : 'Sign In to RURALAI'}</span>
              <ArrowRight className="w-4 h-4" />
            </button>
          </form>

          <div className="mt-8 text-center text-xs text-slate-500">
            <span>By proceeding you agree to sovereign data security & rural cooperative norms.</span>
          </div>

        </div>
      </div>

    </div>
  );
};
