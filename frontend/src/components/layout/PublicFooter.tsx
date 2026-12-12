import React from 'react';
import { Sprout, Heart, ShieldCheck, Cpu } from 'lucide-react';
import { Link } from 'react-router-dom';

export const PublicFooter: React.FC = () => {
  return (
    <footer className="bg-[#050E0A] border-t border-emerald-500/15 py-16 px-4 text-slate-400 text-sm">
      <div className="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-4 gap-10">
        
        {/* Brand Column */}
        <div className="md:col-span-1 space-y-4">
          <div className="flex items-center space-x-3">
            <div className="w-9 h-9 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-700 flex items-center justify-center">
              <Sprout className="w-5 h-5 text-white" />
            </div>
            <span className="text-2xl font-black text-white font-display">
              RURAL<span className="text-cyan-400">AI</span>
            </span>
          </div>
          <p className="text-xs text-slate-400 leading-relaxed">
            "Your Village. Your Business. Your AI."<br />
            An AI-powered hyperlocal business operating system built for India's 65 million rural micro-enterprises.
          </p>
          <div className="flex items-center space-x-2 text-xs text-emerald-400">
            <ShieldCheck className="w-4 h-4" />
            <span>Responsible & Sovereign Rural AI</span>
          </div>
        </div>

        {/* Column 2: Platform */}
        <div className="space-y-3">
          <h5 className="text-xs font-bold text-white uppercase tracking-wider">Enterprise OS</h5>
          <ul className="space-y-2 text-xs">
            <li><Link to="/entrepreneur" className="hover:text-emerald-400 transition">Entrepreneur Overview</Link></li>
            <li><Link to="/entrepreneur/ai" className="hover:text-emerald-400 transition">AI Business Copilot</Link></li>
            <li><Link to="/entrepreneur/finance" className="hover:text-emerald-400 transition">Financial Ledger CRUD</Link></li>
            <li><Link to="/entrepreneur/inventory" className="hover:text-emerald-400 transition">Predictive Inventory</Link></li>
            <li><Link to="/entrepreneur/procurement" className="hover:text-emerald-400 transition">Procurement Clusters</Link></li>
          </ul>
        </div>

        {/* Column 3: Networks & Capital */}
        <div className="space-y-3">
          <h5 className="text-xs font-bold text-white uppercase tracking-wider">Networks & Capital</h5>
          <ul className="space-y-2 text-xs">
            <li><Link to="/investor" className="hover:text-emerald-400 transition">Rural Impact Investor Portal</Link></li>
            <li><Link to="/investor/discover" className="hover:text-emerald-400 transition">Business Discovery Engine</Link></li>
            <li><Link to="/entrepreneur/schemes" className="hover:text-emerald-400 transition">25+ Government Subsidies</Link></li>
            <li><Link to="/entrepreneur/community" className="hover:text-emerald-400 transition">SHG & Cooperative Mode</Link></li>
            <li><Link to="/entrepreneur/network" className="hover:text-emerald-400 transition">Hyperlocal Network Map</Link></li>
          </ul>
        </div>

        {/* Column 4: Supported States & Languages */}
        <div className="space-y-3">
          <h5 className="text-xs font-bold text-white uppercase tracking-wider">Supported Regions</h5>
          <p className="text-xs text-slate-400">
            Tamil Nadu • Kerala • Karnataka • Andhra Pradesh • Telangana • Maharashtra
          </p>
          <div className="pt-2">
            <Link
              to="/language"
              className="inline-block px-3 py-1.5 rounded-lg bg-emerald-950/60 border border-emerald-500/20 text-xs text-emerald-300 hover:border-emerald-400"
            >
              Select Regional Language →
            </Link>
          </div>
          <div className="pt-4 text-[11px] text-slate-500 flex items-center space-x-1">
            <span>Powered by</span>
            <Cpu className="w-3.5 h-3.5 text-cyan-400" />
            <span className="text-slate-400">Gemini & Local AI Engine</span>
          </div>
        </div>

      </div>

      <div className="max-w-7xl mx-auto mt-12 pt-6 border-t border-slate-900 flex flex-col sm:flex-row items-center justify-between text-xs text-slate-500">
        <p>© 2025 RURALAI Systems. Localhost Development Edition.</p>
        <p className="mt-2 sm:mt-0 flex items-center space-x-1">
          <span>Empowering Bharat's Next Economy with</span>
          <Heart className="w-3.5 h-3.5 text-red-500 fill-red-500" />
        </p>
      </div>
    </footer>
  );
};
