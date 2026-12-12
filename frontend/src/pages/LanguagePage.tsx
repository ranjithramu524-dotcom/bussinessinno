import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { Globe, Check, ArrowLeft, ArrowRight, Sparkles } from 'lucide-react';
import { useLanguageStore, LANGUAGES, LanguageOption } from '../store/languageStore';

export const LanguagePage: React.FC = () => {
  const navigate = useNavigate();
  const { currentLanguage, setLanguage } = useLanguageStore();
  const [selectedLang, setSelectedLang] = useState<LanguageOption>(currentLanguage);
  const [dialectPreference, setDialectPreference] = useState<string>('Standard Rural');

  const handleSave = () => {
    setLanguage(selectedLang.code);
    navigate(-1);
  };

  return (
    <div className="min-h-screen bg-[#07130D] text-earth-50 flex flex-col items-center justify-center p-4 relative overflow-hidden">
      {/* Background ambient lighting */}
      <div className="absolute top-1/3 left-1/2 -translate-x-1/2 w-96 h-96 bg-emerald-500/10 rounded-full blur-[120px] pointer-events-none" />

      <div className="w-full max-w-2xl glass-card rounded-3xl p-6 sm:p-10 border border-emerald-500/30 relative z-10 shadow-2xl">
        
        {/* Header */}
        <div className="flex items-center justify-between pb-6 border-b border-emerald-500/15 mb-6">
          <button
            onClick={() => navigate(-1)}
            className="p-2 rounded-xl bg-slate-900/60 border border-emerald-500/20 text-slate-300 hover:text-white transition"
          >
            <ArrowLeft className="w-5 h-5" />
          </button>
          
          <div className="text-center">
            <div className="inline-flex items-center space-x-1.5 px-3 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/30 text-emerald-400 text-xs font-semibold mb-1">
              <Globe className="w-3.5 h-3.5" />
              <span>Multilingual Gateway</span>
            </div>
            <h2 className="text-2xl font-bold text-white">Choose Your Language</h2>
          </div>

          <div className="w-9" /> {/* Spacer */}
        </div>

        <p className="text-xs sm:text-sm text-slate-300 text-center mb-8 max-w-md mx-auto">
          RURALAI is designed for Bharat. Select your native language and dialect preference for voice, navigation, and AI business intelligence.
        </p>

        {/* 6 Language Cards */}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-3.5 mb-8">
          {LANGUAGES.map((lang) => {
            const isSelected = selectedLang.code === lang.code;
            return (
              <button
                key={lang.code}
                onClick={() => setSelectedLang(lang)}
                className={`flex items-center justify-between p-4 rounded-2xl border text-left transition-all ${
                  isSelected
                    ? 'bg-emerald-950/60 border-emerald-400 ring-2 ring-emerald-400/40 shadow-lg shadow-emerald-950'
                    : 'bg-slate-900/50 border-emerald-500/20 hover:border-emerald-500/40'
                }`}
              >
                <div>
                  <div className="text-xl font-bold text-white tracking-wide">{lang.nativeName}</div>
                  <div className="text-xs text-slate-400 font-medium">{lang.name} ({lang.region})</div>
                </div>
                {isSelected && (
                  <div className="w-6 h-6 rounded-full bg-emerald-500 flex items-center justify-center text-slate-950">
                    <Check className="w-4 h-4 stroke-[3]" />
                  </div>
                )}
              </button>
            );
          })}
        </div>

        {/* Regional Dialect Preference */}
        <div className="bg-slate-950/60 rounded-2xl p-4 border border-emerald-500/20 mb-8">
          <label className="block text-xs font-bold text-emerald-400 uppercase tracking-wider mb-2">
            Regional Dialect & Accent Tone
          </label>
          <select
            value={dialectPreference}
            onChange={(e) => setDialectPreference(e.target.value)}
            className="w-full bg-slate-900 border border-emerald-500/30 rounded-xl px-4 py-2.5 text-sm text-white focus:outline-none focus:border-emerald-400"
          >
            <option value="Standard Rural">Standard Rural (Kaveri Delta / Wayanad / Mandya / Deccan)</option>
            <option value="Colloquial Village Mandi">Colloquial Village Mandi (Market Traders Vernacular)</option>
            <option value="Formal Commercial">Formal Commercial (Bank & Cooperative Documentation)</option>
          </select>
        </div>

        {/* Action Buttons */}
        <div className="flex items-center justify-between gap-4">
          <button
            onClick={() => navigate('/')}
            className="px-5 py-3 rounded-xl border border-slate-700 hover:border-slate-500 text-slate-300 text-sm font-semibold transition"
          >
            Cancel
          </button>
          
          <button
            onClick={handleSave}
            className="flex-1 px-6 py-3.5 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white font-bold text-sm shadow-xl shadow-emerald-950 flex items-center justify-center space-x-2 transition"
          >
            <span>Confirm & Continue in {selectedLang.nativeName}</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );
};
