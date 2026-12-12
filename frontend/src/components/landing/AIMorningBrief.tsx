import React from 'react';
import { motion } from 'framer-motion';
import { Sparkles, TrendingUp, DollarSign, Package, CloudSun, AlertCircle, ArrowRight } from 'lucide-react';
import { Link } from 'react-router-dom';

export const AIMorningBrief: React.FC = () => {
  const metrics = [
    { label: "Today's Revenue", value: "₹18,420", icon: DollarSign, trend: "+12.4% vs last week", color: "text-emerald-400", bg: "bg-emerald-500/10", border: "border-emerald-500/30" },
    { label: "Sales Velocity", value: "High Demand", icon: TrendingUp, trend: "Paddy & Oil surge", color: "text-cyan-400", bg: "bg-cyan-500/10", border: "border-cyan-500/30" },
    { label: "Inventory State", value: "Reorder Triggered", icon: Package, trend: "Sesame oil (18 left)", color: "text-amber-400", bg: "bg-amber-500/10", border: "border-amber-500/30" },
    { label: "Weather Risk", value: "Low (30°C)", icon: CloudSun, trend: "48h solar harvest window", color: "text-blue-400", bg: "bg-blue-500/10", border: "border-blue-500/30" },
  ];

  return (
    <div className="w-full max-w-5xl mx-auto py-16 px-4">
      {/* Header Container */}
      <div className="glass-card rounded-3xl p-6 md:p-10 border border-emerald-500/30 relative overflow-hidden">
        {/* Glow ambient background */}
        <div className="absolute top-0 right-0 w-96 h-96 bg-emerald-500/10 rounded-full blur-3xl pointer-events-none" />
        <div className="absolute bottom-0 left-0 w-80 h-80 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" />

        <div className="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-6 pb-8 border-b border-emerald-500/15">
          <div>
            <div className="inline-flex items-center space-x-2 px-3 py-1 rounded-full bg-cyan-500/10 border border-cyan-500/30 text-cyan-400 text-xs font-semibold mb-3">
              <Sparkles className="w-3.5 h-3.5" />
              <span>Autonomous Business Intelligence Briefing</span>
            </div>
            <h3 className="text-3xl sm:text-4xl font-extrabold text-white tracking-tight">
              Good Morning, <span className="text-gradient-emerald">Arun</span>
            </h3>
            <p className="text-slate-300 text-sm sm:text-base mt-1">
              Here is your hyperlocal enterprise briefing for <strong className="text-white">Thanjavur Bio-Harvest Organics</strong>.
            </p>
          </div>

          <Link
            to="/entrepreneur"
            className="self-start md:self-auto inline-flex items-center space-x-2 px-5 py-2.5 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-700 hover:from-emerald-500 hover:to-teal-600 text-white text-sm font-semibold shadow-lg shadow-emerald-900/30 transition-all duration-300"
          >
            <span>Launch My Dashboard</span>
            <ArrowRight className="w-4 h-4" />
          </Link>
        </div>

        {/* 4 Metrics Cards */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 my-8">
          {metrics.map((m, idx) => {
            const Icon = m.icon;
            return (
              <motion.div
                key={m.label}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.4, delay: idx * 0.1 }}
                className={`rounded-2xl p-5 border ${m.border} bg-slate-900/60 backdrop-blur-md relative overflow-hidden group hover:border-emerald-400/50 transition-all`}
              >
                <div className="flex items-center justify-between mb-3">
                  <span className="text-xs font-medium text-slate-400">{m.label}</span>
                  <div className={`p-2 rounded-lg ${m.bg}`}>
                    <Icon className={`w-4 h-4 ${m.color}`} />
                  </div>
                </div>
                <div className="text-2xl font-bold text-white tracking-tight">{m.value}</div>
                <div className="text-xs text-slate-300 mt-1 flex items-center space-x-1">
                  <span>{m.trend}</span>
                </div>
              </motion.div>
            );
          })}
        </div>

        {/* AI Recommendation Banner */}
        <motion.div
          initial={{ opacity: 0, scale: 0.98 }}
          whileInView={{ opacity: 1, scale: 1 }}
          viewport={{ once: true }}
          className="rounded-2xl p-5 sm:p-6 bg-gradient-to-r from-cyan-950/70 via-slate-900/80 to-emerald-950/70 border border-cyan-500/40 relative overflow-hidden"
        >
          <div className="flex flex-col sm:flex-row sm:items-start space-y-3 sm:space-y-0 sm:space-x-4">
            <div className="p-3 rounded-xl bg-cyan-500/20 text-cyan-300 self-start">
              <Sparkles className="w-6 h-6" />
            </div>
            <div className="flex-1">
              <div className="flex items-center space-x-2 mb-1">
                <span className="text-xs font-bold uppercase tracking-wider text-cyan-400">AI Strategic Recommendation</span>
                <span className="px-2 py-0.5 rounded text-[10px] bg-cyan-500/20 text-cyan-200">High Confidence (96%)</span>
              </div>
              <p className="text-slate-100 text-sm sm:text-base leading-relaxed">
                "Demand for fresh traditional organic produce is expected to surge this weekend due to the local shandy festival. Consider increasing sesame oil inventory by <strong className="text-cyan-300">15%</strong> and pledge to the active <strong className="text-emerald-300">Thanjavur Bio-Fertilizer Syndicate</strong> to capture ₹220/bag input savings."
              </p>
              
              <div className="mt-4 flex flex-wrap gap-2">
                <Link
                  to="/entrepreneur/inventory"
                  className="text-xs px-3.5 py-1.5 rounded-lg bg-cyan-500/20 hover:bg-cyan-500/30 text-cyan-200 font-medium transition"
                >
                  Restock Sesame Oil →
                </Link>
                <Link
                  to="/entrepreneur/procurement"
                  className="text-xs px-3.5 py-1.5 rounded-lg bg-emerald-500/20 hover:bg-emerald-500/30 text-emerald-200 font-medium transition"
                >
                  View Procurement Cluster →
                </Link>
              </div>
            </div>
          </div>
        </motion.div>
      </div>
    </div>
  );
};
