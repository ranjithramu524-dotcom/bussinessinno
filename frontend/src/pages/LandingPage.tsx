import React from 'react';
import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';
import { 
  Sparkles, ArrowRight, ShieldCheck, Users, Landmark, 
  TrendingUp, Store, Cpu, Layers, CheckCircle2, ChevronRight 
} from 'lucide-react';
import { useLenis } from '../hooks/useLenis';
import { VillageHero3D } from '../components/landing/VillageHero3D';
import { EconomicRadar } from '../components/landing/EconomicRadar';
import { VillageEconomy } from '../components/landing/VillageEconomy';
import { AIMorningBrief } from '../components/landing/AIMorningBrief';
import { PublicNavbar } from '../components/layout/PublicNavbar';
import { PublicFooter } from '../components/layout/PublicFooter';

export const LandingPage: React.FC = () => {
  useLenis();

  return (
    <div className="min-h-screen bg-[#07130D] text-earth-50 relative selection:bg-emerald-500/30 selection:text-emerald-200">
      <PublicNavbar />

      {/* ========================================================================= */}
      {/* SECTION 1: CINEMATIC HERO */}
      {/* ========================================================================= */}
      <section id="hero" className="relative pt-32 pb-20 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto overflow-hidden">
        {/* Background glow effects */}
        <div className="absolute top-1/4 left-1/2 -translate-x-1/2 w-[600px] h-[350px] bg-emerald-500/10 rounded-full blur-[140px] pointer-events-none" />
        <div className="absolute top-1/3 right-10 w-[300px] h-[250px] bg-cyan-500/10 rounded-full blur-[100px] pointer-events-none" />

        <div className="text-center max-w-4xl mx-auto mb-12">
          <motion.div 
            initial={{ opacity: 0, y: -15 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
            className="inline-flex items-center space-x-2 px-4 py-1.5 rounded-full bg-emerald-500/10 border border-emerald-500/30 text-emerald-300 text-xs sm:text-sm font-semibold mb-6 shadow-sm shadow-emerald-500/10"
          >
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
            <span>The AI Hyperlocal Operating System for Bharat</span>
          </motion.div>

          <motion.h1 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.1 }}
            className="text-4xl sm:text-6xl lg:text-7xl font-black tracking-tight text-white font-display leading-[1.1]"
          >
            Your Village. <br />
            <span className="text-gradient-emerald">Your Business.</span> <br />
            <span className="text-gradient-cyan">Your AI.</span>
          </motion.h1>

          <motion.p 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.2 }}
            className="mt-6 text-base sm:text-xl text-slate-300 max-w-2xl mx-auto leading-relaxed"
          >
            RURALAI connects rural entrepreneurs with markets, investors, suppliers, government schemes, and intelligent business insights — all in one place.
          </motion.p>

          {/* Call to Actions */}
          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.3 }}
            className="mt-10 flex flex-col sm:flex-row items-center justify-center gap-4"
          >
            <Link
              to="/auth?mode=register"
              className="w-full sm:w-auto px-8 py-4 rounded-xl bg-gradient-to-r from-emerald-500 via-emerald-600 to-teal-700 hover:from-emerald-400 hover:to-teal-600 text-white font-bold text-base shadow-xl shadow-emerald-950/60 flex items-center justify-center space-x-2 group transition-all duration-300"
            >
              <span>Start Your Business</span>
              <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
            </Link>

            <Link
              to="/entrepreneur"
              className="w-full sm:w-auto px-8 py-4 rounded-xl glass-card border-emerald-500/30 hover:border-emerald-400 text-white font-bold text-base flex items-center justify-center space-x-2 transition-all duration-300"
            >
              <Cpu className="w-5 h-5 text-cyan-400" />
              <span>Explore the Rural Network</span>
            </Link>
          </motion.div>
        </div>

        {/* Dynamic 3D / Canvas Living Village Ecosystem Hero */}
        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.8, delay: 0.4 }}
          className="mt-6"
        >
          <VillageHero3D />
        </motion.div>
      </section>

      {/* ========================================================================= */}
      {/* SECTION 2: THE RURAL NETWORK NUMBERS */}
      {/* ========================================================================= */}
      <section className="py-12 border-y border-emerald-500/10 bg-slate-950/40">
        <div className="max-w-7xl mx-auto px-4 grid grid-cols-2 md:grid-cols-4 gap-6 text-center">
          <div>
            <div className="text-3xl md:text-4xl font-extrabold text-white">20+</div>
            <div className="text-xs sm:text-sm text-slate-400 mt-1">Seeded Rural Entrepreneurs</div>
          </div>
          <div>
            <div className="text-3xl md:text-4xl font-extrabold text-emerald-400">25</div>
            <div className="text-xs sm:text-sm text-slate-400 mt-1">Verified Central & State Schemes</div>
          </div>
          <div>
            <div className="text-3xl md:text-4xl font-extrabold text-cyan-400">10</div>
            <div className="text-xs sm:text-sm text-slate-400 mt-1">Group Procurement Clusters</div>
          </div>
          <div>
            <div className="text-3xl md:text-4xl font-extrabold text-amber-400">99.8%</div>
            <div className="text-xs sm:text-sm text-slate-400 mt-1">Local Business Health Telemetry</div>
          </div>
        </div>
      </section>

      {/* ========================================================================= */}
      {/* SECTION 3: SIGNATURE RURAL ECONOMIC RADAR */}
      {/* ========================================================================= */}
      <section id="radar" className="relative py-12">
        <EconomicRadar />
      </section>

      {/* ========================================================================= */}
      {/* SECTION 4: VILLAGE ECONOMY SIMULATION MODE */}
      {/* ========================================================================= */}
      <section id="village-mode" className="relative py-12 border-t border-emerald-500/10">
        <VillageEconomy />
      </section>

      {/* ========================================================================= */}
      {/* SECTION 5: AI MORNING BRIEF ("Good Morning, Arun") */}
      {/* ========================================================================= */}
      <section id="morning-brief" className="relative py-12 border-t border-emerald-500/10">
        <AIMorningBrief />
      </section>

      {/* ========================================================================= */}
      {/* SECTION 6: PROCUREMENT CLUSTERS ("Buy Together. Save Together.") */}
      {/* ========================================================================= */}
      <section id="procurement" className="py-20 px-4 max-w-7xl mx-auto">
        <div className="text-center max-w-3xl mx-auto mb-12">
          <span className="text-xs font-bold text-emerald-400 uppercase tracking-wider bg-emerald-500/10 px-3 py-1 rounded-full border border-emerald-500/30">
            Collective Bargaining Power
          </span>
          <h3 className="text-3xl md:text-4xl font-black text-white mt-3 font-display">
            Buy Together. <span className="text-gradient-emerald">Save Together.</span>
          </h3>
          <p className="text-slate-300 text-sm md:text-base mt-2">
            Why pay retail prices for seeds, fertilizers, packaging, and solar equipment? Join local syndicates to unlock genuine wholesale discounts.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {/* Card 1 */}
          <div className="glass-card rounded-2xl p-6 border-emerald-500/30 relative overflow-hidden">
            <div className="flex justify-between items-start mb-4">
              <span className="text-xs px-2.5 py-1 rounded-full bg-emerald-500/20 text-emerald-300 font-bold">
                Thanjavur Delta
              </span>
              <span className="text-xs text-amber-400 font-bold">3 Days Left</span>
            </div>
            <h4 className="text-lg font-bold text-white mb-2">NPK Organic Bio-Fertilizer 50kg</h4>
            <div className="flex items-baseline space-x-2 mb-4">
              <span className="text-2xl font-extrabold text-white">₹980</span>
              <span className="text-sm text-slate-400 line-through">₹1,200</span>
              <span className="text-xs font-bold text-emerald-400">Save 18.3%</span>
            </div>
            
            {/* Progress Bar */}
            <div className="space-y-1 mb-6">
              <div className="flex justify-between text-xs text-slate-400">
                <span>Progress (72 / 100 bags)</span>
                <span className="text-white font-bold">72%</span>
              </div>
              <div className="w-full h-2 rounded-full bg-slate-800 overflow-hidden">
                <div className="h-full bg-gradient-to-r from-emerald-500 to-cyan-400 rounded-full w-[72%]" />
              </div>
            </div>

            <Link
              to="/entrepreneur/procurement"
              className="w-full py-2.5 rounded-xl bg-emerald-600/30 hover:bg-emerald-600/50 border border-emerald-500/40 text-emerald-200 text-xs font-bold flex items-center justify-center space-x-1 transition"
            >
              <span>Pledge & Save ₹220/Bag</span>
              <ChevronRight className="w-4 h-4" />
            </Link>
          </div>

          {/* Card 2 */}
          <div className="glass-card rounded-2xl p-6 border-emerald-500/30 relative overflow-hidden">
            <div className="flex justify-between items-start mb-4">
              <span className="text-xs px-2.5 py-1 rounded-full bg-cyan-500/20 text-cyan-300 font-bold">
                Wayanad Highland
              </span>
              <span className="text-xs text-amber-400 font-bold">6 Days Left</span>
            </div>
            <h4 className="text-lg font-bold text-white mb-2">Certified Groundnut Seed Consignment</h4>
            <div className="flex items-baseline space-x-2 mb-4">
              <span className="text-2xl font-extrabold text-white">₹3,450</span>
              <span className="text-sm text-slate-400 line-through">₹4,200</span>
              <span className="text-xs font-bold text-emerald-400">Save ₹750/Bag</span>
            </div>
            
            <div className="space-y-1 mb-6">
              <div className="flex justify-between text-xs text-slate-400">
                <span>Progress (48 / 60 bags)</span>
                <span className="text-white font-bold">80%</span>
              </div>
              <div className="w-full h-2 rounded-full bg-slate-800 overflow-hidden">
                <div className="h-full bg-gradient-to-r from-cyan-500 to-emerald-400 rounded-full w-[80%]" />
              </div>
            </div>

            <Link
              to="/entrepreneur/procurement"
              className="w-full py-2.5 rounded-xl bg-cyan-600/30 hover:bg-cyan-600/50 border border-cyan-500/40 text-cyan-200 text-xs font-bold flex items-center justify-center space-x-1 transition"
            >
              <span>Join Syndicate</span>
              <ChevronRight className="w-4 h-4" />
            </Link>
          </div>

          {/* Card 3 */}
          <div className="glass-card rounded-2xl p-6 border-emerald-500/30 relative overflow-hidden">
            <div className="flex justify-between items-start mb-4">
              <span className="text-xs px-2.5 py-1 rounded-full bg-pink-500/20 text-pink-300 font-bold">
                Mandya Dairy
              </span>
              <span className="text-xs text-amber-400 font-bold">8 Days Left</span>
            </div>
            <h4 className="text-lg font-bold text-white mb-2">A2 Cattle Cottonseed Silage Bags</h4>
            <div className="flex items-baseline space-x-2 mb-4">
              <span className="text-2xl font-extrabold text-white">₹1,450</span>
              <span className="text-sm text-slate-400 line-through">₹1,800</span>
              <span className="text-xs font-bold text-emerald-400">Save ₹350/Bag</span>
            </div>
            
            <div className="space-y-1 mb-6">
              <div className="flex justify-between text-xs text-slate-400">
                <span>Progress (160 / 200 bags)</span>
                <span className="text-white font-bold">80%</span>
              </div>
              <div className="w-full h-2 rounded-full bg-slate-800 overflow-hidden">
                <div className="h-full bg-gradient-to-r from-pink-500 to-amber-400 rounded-full w-[80%]" />
              </div>
            </div>

            <Link
              to="/entrepreneur/procurement"
              className="w-full py-2.5 rounded-xl bg-pink-600/30 hover:bg-pink-600/50 border border-pink-500/40 text-pink-200 text-xs font-bold flex items-center justify-center space-x-1 transition"
            >
              <span>Join Syndicate</span>
              <ChevronRight className="w-4 h-4" />
            </Link>
          </div>
        </div>
      </section>

      {/* ========================================================================= */}
      {/* SECTION 7: FINAL CINEMATIC CALL TO ACTION */}
      {/* ========================================================================= */}
      <section className="py-24 px-4 max-w-5xl mx-auto text-center relative overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-b from-transparent via-emerald-950/20 to-transparent pointer-events-none" />
        
        <div className="glass-card rounded-3xl p-10 md:p-16 border-emerald-500/40 relative z-10">
          <span className="text-xs font-bold uppercase tracking-wider text-cyan-400 bg-cyan-500/10 px-4 py-1.5 rounded-full border border-cyan-500/30 inline-block mb-4">
            Build The Next Rural Economy
          </span>

          <h2 className="text-3xl sm:text-5xl font-black text-white tracking-tight max-w-3xl mx-auto leading-tight font-display">
            "Your village already has an economy.<br />
            <span className="text-gradient-emerald">RURALAI helps you see it, connect it and grow it."</span>
          </h2>

          <p className="text-slate-300 text-sm sm:text-lg max-w-xl mx-auto mt-4 mb-8">
            Experience the operating system connecting Bharat's farmers, artisans, and rural enterprises with modern capital and AI intelligence.
          </p>

          <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
            <Link
              to="/auth?mode=register"
              className="w-full sm:w-auto px-8 py-4 rounded-xl bg-gradient-to-r from-emerald-500 to-teal-700 hover:from-emerald-400 hover:to-teal-600 text-white font-bold text-base shadow-xl shadow-emerald-950/80 transition"
            >
              Start Your Business
            </Link>
            <Link
              to="/entrepreneur"
              className="w-full sm:w-auto px-8 py-4 rounded-xl border border-emerald-500/30 hover:border-emerald-400 bg-slate-900/60 text-white font-bold text-base transition"
            >
              Explore Rural Network
            </Link>
          </div>
        </div>
      </section>

      <PublicFooter />
    </div>
  );
};
