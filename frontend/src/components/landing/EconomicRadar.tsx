import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  TrendingUp, Users, Package, Truck, Landmark, 
  CloudSun, Sparkles, Brain, DollarSign, Calendar
} from 'lucide-react';

interface RadarNode {
  id: string;
  label: string;
  category: string;
  icon: any;
  angle: number; // degrees
  distance: number; // % from center
  value: string;
  insight: string;
  color: string;
}

const RADAR_NODES: RadarNode[] = [
  { id: 'revenue', label: 'Revenue', category: 'Finance', icon: DollarSign, angle: 0, distance: 38, value: '₹48,500/mo', insight: '+14.2% month-on-month growth across mandi and direct buyers.', color: '#10B981' },
  { id: 'customers', label: 'Customers', category: 'Market', icon: Users, angle: 36, distance: 44, value: '142 Buyers', insight: 'High repeat order rate from local hotels and village shandy.', color: '#3B82F6' },
  { id: 'inventory', label: 'Inventory', category: 'Supply', icon: Package, angle: 72, distance: 36, value: '3 Alerts', insight: 'Sesame oil low-stock (18 units). Demand surge predicted this weekend.', color: '#F59E0B' },
  { id: 'suppliers', label: 'Suppliers', category: 'Inputs', icon: Truck, angle: 108, distance: 42, value: '4 Linked', insight: 'Joined Thanjavur Bio-Fertilizer group syndicate saving ₹220/bag.', color: '#8B5CF6' },
  { id: 'schemes', label: 'Govt Schemes', category: 'Policy', icon: Landmark, angle: 144, distance: 38, value: '₹10L Subsidy', insight: 'Eligible for PMFME 35% capital subsidy for food processing unit.', color: '#EC4899' },
  { id: 'weather', label: 'Weather', category: 'Climate', icon: CloudSun, angle: 180, distance: 45, value: '30°C Sunny', insight: 'Favorable low-rain window for open-field drying and harvesting.', color: '#06B6D4' },
  { id: 'festivals', label: 'Festivals', category: 'Demand Catalyst', icon: Calendar, angle: 216, distance: 39, value: 'Pongal / Harvest', insight: 'Expected +30% seasonal surge in organic rice and sweets orders.', color: '#EAB308' },
  { id: 'demand', label: 'Demand', category: 'Forecasting', icon: TrendingUp, angle: 252, distance: 43, value: 'High (+18%)', insight: 'Surplus buyer capacity seeking chemical-free traditional grains.', color: '#14B8A6' },
  { id: 'investors', label: 'Investors', category: 'Capital', icon: Sparkles, angle: 288, distance: 37, value: '94% Match', insight: 'Kaveri Rural Impact Fund reviewed your business health score.', color: '#F43F5E' },
  { id: 'ai', label: 'AI Copilot', category: 'Intelligence', icon: Brain, angle: 324, distance: 41, value: 'Active', insight: 'Real-time proactive margin optimization & procurement syndicate alerts.', color: '#6366F1' },
];

export const EconomicRadar: React.FC = () => {
  const [activeNode, setActiveNode] = useState<RadarNode | null>(RADAR_NODES[0]);

  return (
    <div className="relative w-full max-w-5xl mx-auto py-12 px-4">
      <div className="text-center mb-8">
        <div className="inline-flex items-center space-x-2 px-3 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/30 text-emerald-400 text-xs font-semibold uppercase tracking-wider mb-3">
          <Brain className="w-3.5 h-3.5" />
          <span>Signature System Visual</span>
        </div>
        <h3 className="text-3xl md:text-4xl font-extrabold text-white tracking-tight">
          Rural Economic <span className="text-gradient-emerald">Radar</span>
        </h3>
        <p className="text-slate-400 text-sm md:text-base max-w-xl mx-auto mt-2">
          Your business is not an island. RURALAI maps every economic force acting upon your enterprise in real time.
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
        {/* The Animated Circular Radar Display */}
        <div className="lg:col-span-8 flex justify-center">
          <div className="relative w-[340px] h-[340px] sm:w-[460px] sm:h-[460px] flex items-center justify-center">
            
            {/* Concentric Radar Rings */}
            <div className="absolute inset-0 rounded-full border border-emerald-500/10 pointer-events-none" />
            <div className="absolute inset-8 sm:inset-12 rounded-full border border-emerald-500/15 border-dashed pointer-events-none animate-spin-slow" />
            <div className="absolute inset-16 sm:inset-24 rounded-full border border-emerald-500/20 pointer-events-none" />
            <div className="absolute inset-28 sm:inset-40 rounded-full border border-emerald-500/25 pointer-events-none" />

            {/* Radar Sweep Animation */}
            <div 
              className="absolute inset-0 rounded-full pointer-events-none"
              style={{
                background: 'conic-gradient(from 0deg at 50% 50%, rgba(6, 182, 212, 0.25) 0deg, transparent 65deg, transparent 360deg)',
                animation: 'spin 8s linear infinite'
              }}
            />

            {/* Center Node: My Business */}
            <motion.div 
              whileHover={{ scale: 1.08 }}
              className="relative z-20 w-24 h-24 sm:w-28 sm:h-28 rounded-full bg-gradient-to-br from-emerald-600 to-teal-900 border-2 border-emerald-300 shadow-[0_0_35px_rgba(16,185,129,0.5)] flex flex-col items-center justify-center text-center p-2 cursor-pointer"
            >
              <div className="w-2 h-2 rounded-full bg-emerald-300 animate-ping mb-1" />
              <span className="text-white text-xs font-bold uppercase tracking-wider leading-tight">My Business</span>
              <span className="text-[10px] text-emerald-200 mt-0.5 font-medium">Health: 87/100</span>
            </motion.div>

            {/* Orbiting Satellite Nodes */}
            {RADAR_NODES.map((node) => {
              const rad = (node.angle * Math.PI) / 180;
              // Responsive radius based on screen
              const radius = 175; // px approx for center
              const x = Math.cos(rad) * radius;
              const y = Math.sin(rad) * radius;
              const isSelected = activeNode?.id === node.id;
              const IconComp = node.icon;

              return (
                <div
                  key={node.id}
                  className="absolute z-30"
                  style={{
                    transform: `translate(${x}px, ${y}px)`
                  }}
                >
                  <motion.button
                    onClick={() => setActiveNode(node)}
                    whileHover={{ scale: 1.25 }}
                    whileTap={{ scale: 0.95 }}
                    className={`relative p-2.5 sm:p-3 rounded-full flex items-center justify-center transition-all duration-300 shadow-lg ${
                      isSelected
                        ? 'bg-white text-slate-900 ring-4 ring-cyan-400/80 shadow-[0_0_20px_rgba(34,211,238,0.8)]'
                        : 'bg-slate-900/90 text-slate-200 border border-emerald-500/30 hover:border-cyan-400'
                    }`}
                    style={{
                      borderColor: isSelected ? '#FFFFFF' : node.color + '88'
                    }}
                    title={node.label}
                  >
                    <IconComp className="w-4 h-4 sm:w-5 sm:h-5" style={{ color: isSelected ? '#0B1E15' : node.color }} />
                    <span className="sr-only">{node.label}</span>
                  </motion.button>
                  
                  {/* Subtle Node Title Tag */}
                  <span className="absolute -bottom-5 left-1/2 -translate-x-1/2 text-[10px] font-medium whitespace-nowrap text-slate-400 pointer-events-none">
                    {node.label}
                  </span>
                </div>
              );
            })}
          </div>
        </div>

        {/* Interactive Information Card */}
        <div className="lg:col-span-4">
          <AnimatePresence mode="wait">
            {activeNode && (
              <motion.div
                key={activeNode.id}
                initial={{ opacity: 0, y: 15 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -15 }}
                transition={{ duration: 0.25 }}
                className="glass-card rounded-2xl p-6 border-emerald-500/30 relative overflow-hidden"
              >
                <div className="absolute top-0 right-0 w-32 h-32 bg-emerald-500/5 rounded-full blur-2xl pointer-events-none" />
                
                <div className="flex items-center justify-between mb-4">
                  <div className="flex items-center space-x-3">
                    <div 
                      className="p-3 rounded-xl"
                      style={{ backgroundColor: activeNode.color + '20' }}
                    >
                      <activeNode.icon className="w-6 h-6" style={{ color: activeNode.color }} />
                    </div>
                    <div>
                      <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider">{activeNode.category}</span>
                      <h4 className="text-xl font-bold text-white">{activeNode.label}</h4>
                    </div>
                  </div>
                  <span 
                    className="px-2.5 py-1 rounded-full text-xs font-bold"
                    style={{ backgroundColor: activeNode.color + '25', color: activeNode.color }}
                  >
                    {activeNode.value}
                  </span>
                </div>

                <div className="bg-slate-950/60 rounded-xl p-4 border border-emerald-500/10 mb-5">
                  <div className="text-xs text-emerald-400 font-semibold mb-1 flex items-center space-x-1.5">
                    <Brain className="w-3.5 h-3.5" />
                    <span>AI Copilot Live Reading</span>
                  </div>
                  <p className="text-sm text-slate-200 leading-relaxed">{activeNode.insight}</p>
                </div>

                <div className="flex items-center justify-between text-xs text-slate-400 border-t border-slate-800/80 pt-4">
                  <span>Economic Synchronization</span>
                  <span className="text-emerald-400 font-semibold">99.8% Calibrated</span>
                </div>
              </motion.div>
            )}
          </AnimatePresence>
        </div>
      </div>
    </div>
  );
};
