import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Network, Sparkles, Building2, Store, Users, Landmark, Cpu, ZoomIn, ZoomOut, RotateCcw } from 'lucide-react';

interface EconomyEntity {
  id: string;
  name: string;
  type: 'ENTREPRENEUR' | 'BUSINESS' | 'SUPPLIER' | 'INVESTOR' | 'COMMUNITY' | 'GOVERNMENT' | 'AI';
  x: number; // %
  y: number; // %
  size: number;
  color: string;
  description: string;
  metric: string;
}

const ENTITIES: EconomyEntity[] = [
  { id: 'ai_core', name: 'RURALAI Neural Core', type: 'AI', x: 50, y: 50, size: 54, color: '#06B6D4', description: 'Real-time market balancing, subsidy matching, and demand prediction.', metric: '100% Calibrated' },
  { id: 'arun_biz', name: 'Thanjavur Bio-Harvest', type: 'BUSINESS', x: 35, y: 36, size: 42, color: '#10B981', description: 'Organic paddy, millets & cold-pressed sesame oil enterprise.', metric: 'Health: 87/100' },
  { id: 'dairy_coop', name: 'Marudham A2 Dairy', type: 'BUSINESS', x: 65, y: 34, size: 40, color: '#10B981', description: 'Desi Gir & Kangayam cow A2 milk and curd collective.', metric: 'Health: 89/100' },
  { id: 'kaveri_supplier', name: 'Kaveri Bio-Agri Inputs', type: 'SUPPLIER', x: 22, y: 52, size: 38, color: '#3B82F6', description: 'Wholesale bio-fertilizer and non-GMO certified seeds depot.', metric: 'Rating: 4.9★' },
  { id: 'solar_machinery', name: 'SunPower Rural Solar', type: 'SUPPLIER', x: 78, y: 50, size: 38, color: '#3B82F6', description: 'Standalone 5HP solar irrigation pumpsets and solar dryers.', metric: 'Rating: 4.8★' },
  { id: 'kaveri_fund', name: 'Kaveri Rural Impact Fund', type: 'INVESTOR', x: 28, y: 72, size: 40, color: '#EC4899', description: '₹50 Lakhs active deployment pool for Tamil Nadu agro businesses.', metric: 'Active Deals: 4' },
  { id: 'nabard_gov', name: 'NABARD & MSME Schemes', type: 'GOVERNMENT', x: 72, y: 72, size: 40, color: '#8B5CF6', description: 'PMFME, PMEGP & PM-KUSUM capital subsidy allocation desk.', metric: '25 Active Schemes' },
  { id: 'shg_women', name: 'Kaveri Mahalir SHG', type: 'COMMUNITY', x: 50, y: 22, size: 38, color: '#F59E0B', description: 'Village cooperative banking, mutual lending, and collective packaging.', metric: '98.5% Repayment' }
];

export const VillageEconomy: React.FC = () => {
  const [selectedEntity, setSelectedEntity] = useState<EconomyEntity>(ENTITIES[0]);
  const [scale, setScale] = useState(1);

  const connections = [
    { from: 'ai_core', to: 'arun_biz' },
    { from: 'ai_core', to: 'dairy_coop' },
    { from: 'ai_core', to: 'kaveri_supplier' },
    { from: 'ai_core', to: 'solar_machinery' },
    { from: 'ai_core', to: 'kaveri_fund' },
    { from: 'ai_core', to: 'nabard_gov' },
    { from: 'ai_core', to: 'shg_women' },
    { from: 'arun_biz', to: 'kaveri_supplier' },
    { from: 'arun_biz', to: 'shg_women' },
    { from: 'dairy_coop', to: 'solar_machinery' },
    { from: 'arun_biz', to: 'kaveri_fund' },
    { from: 'arun_biz', to: 'nabard_gov' },
  ];

  return (
    <div className="w-full max-w-6xl mx-auto py-16 px-4">
      <div className="flex flex-col md:flex-row md:items-end justify-between mb-8 gap-4">
        <div>
          <div className="inline-flex items-center space-x-2 px-3 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/30 text-emerald-400 text-xs font-semibold mb-2">
            <Network className="w-3.5 h-3.5" />
            <span>Interactive Village Network</span>
          </div>
          <h3 className="text-3xl md:text-4xl font-extrabold text-white tracking-tight">
            Village Economy <span className="text-gradient-emerald">Simulation Mode</span>
          </h3>
          <p className="text-slate-400 text-sm md:text-base mt-1">
            Click nodes to inspect micro-relationships across the rural economic graph.
          </p>
        </div>

        {/* Zoom Controls */}
        <div className="flex items-center space-x-2 self-start md:self-auto bg-slate-900/90 border border-emerald-500/20 rounded-xl p-1">
          <button 
            onClick={() => setScale(s => Math.min(s + 0.15, 1.4))}
            className="p-2 text-slate-300 hover:text-white hover:bg-emerald-500/20 rounded-lg transition"
            title="Zoom In"
          >
            <ZoomIn className="w-4 h-4" />
          </button>
          <button 
            onClick={() => setScale(s => Math.max(s - 0.15, 0.85))}
            className="p-2 text-slate-300 hover:text-white hover:bg-emerald-500/20 rounded-lg transition"
            title="Zoom Out"
          >
            <ZoomOut className="w-4 h-4" />
          </button>
          <button 
            onClick={() => setScale(1)}
            className="p-2 text-slate-300 hover:text-white hover:bg-emerald-500/20 rounded-lg transition"
            title="Reset Zoom"
          >
            <RotateCcw className="w-4 h-4" />
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        {/* Interactive Canvas Graph */}
        <div className="lg:col-span-8 glass-card rounded-3xl h-[460px] md:h-[520px] relative overflow-hidden flex items-center justify-center p-4">
          <div 
            className="w-full h-full relative transition-transform duration-300 ease-out"
            style={{ transform: `scale(${scale})` }}
          >
            {/* SVG Connecting Lines */}
            <svg className="absolute inset-0 w-full h-full pointer-events-none">
              {connections.map((conn, idx) => {
                const n1 = ENTITIES.find(e => e.id === conn.from);
                const n2 = ENTITIES.find(e => e.id === conn.to);
                if (!n1 || !n2) return null;

                const isHighlighted = selectedEntity.id === n1.id || selectedEntity.id === n2.id;

                return (
                  <line
                    key={idx}
                    x1={`${n1.x}%`}
                    y1={`${n1.y}%`}
                    x2={`${n2.x}%`}
                    y2={`${n2.y}%`}
                    stroke={isHighlighted ? '#22D3EE' : 'rgba(82, 183, 136, 0.2)'}
                    strokeWidth={isHighlighted ? 2.5 : 1.2}
                    strokeDasharray={isHighlighted ? '4 2' : undefined}
                  />
                );
              })}
            </svg>

            {/* Entity Nodes */}
            {ENTITIES.map((entity) => {
              const isSelected = selectedEntity.id === entity.id;

              return (
                <div
                  key={entity.id}
                  onClick={() => setSelectedEntity(entity)}
                  className="absolute -translate-x-1/2 -translate-y-1/2 cursor-pointer z-10 group"
                  style={{ left: `${entity.x}%`, top: `${entity.y}%` }}
                >
                  <motion.div
                    whileHover={{ scale: 1.15 }}
                    className={`rounded-full flex items-center justify-center shadow-lg transition-all ${
                      isSelected
                        ? 'ring-4 ring-white shadow-[0_0_25px_rgba(34,211,238,0.8)]'
                        : 'border-2'
                    }`}
                    style={{
                      width: `${entity.size}px`,
                      height: `${entity.size}px`,
                      backgroundColor: isSelected ? entity.color : '#0B1E15',
                      borderColor: entity.color
                    }}
                  >
                    {entity.type === 'AI' && <Cpu className="w-6 h-6 text-white animate-pulse" />}
                    {entity.type === 'BUSINESS' && <Store className="w-5 h-5" style={{ color: isSelected ? '#FFFFFF' : entity.color }} />}
                    {entity.type === 'SUPPLIER' && <Building2 className="w-5 h-5" style={{ color: isSelected ? '#FFFFFF' : entity.color }} />}
                    {entity.type === 'INVESTOR' && <Sparkles className="w-5 h-5" style={{ color: isSelected ? '#FFFFFF' : entity.color }} />}
                    {entity.type === 'COMMUNITY' && <Users className="w-5 h-5" style={{ color: isSelected ? '#FFFFFF' : entity.color }} />}
                    {entity.type === 'GOVERNMENT' && <Landmark className="w-5 h-5" style={{ color: isSelected ? '#FFFFFF' : entity.color }} />}
                  </motion.div>

                  <div className="absolute top-full left-1/2 -translate-x-1/2 mt-1 whitespace-nowrap text-[11px] font-semibold text-slate-200 bg-slate-950/80 px-2 py-0.5 rounded pointer-events-none">
                    {entity.name}
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Selected Node Details Card */}
        <div className="lg:col-span-4 glass-card rounded-3xl p-6 border-emerald-500/30">
          <div className="flex items-center space-x-2 text-xs font-bold uppercase tracking-wider text-slate-400 mb-2">
            <span>Entity Inspector</span>
            <span>•</span>
            <span style={{ color: selectedEntity.color }}>{selectedEntity.type}</span>
          </div>

          <h4 className="text-2xl font-bold text-white mb-2">{selectedEntity.name}</h4>
          
          <div className="inline-block px-3 py-1 rounded-full text-xs font-bold mb-4" style={{ backgroundColor: selectedEntity.color + '20', color: selectedEntity.color }}>
            {selectedEntity.metric}
          </div>

          <p className="text-sm text-slate-300 leading-relaxed mb-6">
            {selectedEntity.description}
          </p>

          <div className="bg-slate-950/60 rounded-2xl p-4 border border-emerald-500/15">
            <h5 className="text-xs font-bold text-emerald-400 uppercase tracking-wider mb-2">Connected Network Links</h5>
            <ul className="text-xs text-slate-300 space-y-1.5">
              <li>• Realtime price synchronization with Mandi</li>
              <li>• Automated bulk purchasing discount eligibility</li>
              <li>• Verified Aadhaar KYC & credit trust telemetry</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};
