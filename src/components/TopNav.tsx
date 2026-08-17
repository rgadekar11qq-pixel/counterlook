import React from 'react';
import { Sparkles, RefreshCw, Cpu, CheckCircle2, ShieldCheck } from 'lucide-react';

interface TopNavProps {
  currentScreen: 1 | 2 | 3;
  onNavigate: (screen: 1 | 2 | 3) => void;
  onReset: () => void;
  isSimulating: boolean;
}

export const TopNav: React.FC<TopNavProps> = ({
  currentScreen,
  onNavigate,
  onReset,
  isSimulating
}) => {
  return (
    <header className="sticky top-0 z-50 bg-[#0A0B0E]/90 backdrop-blur-md border-b border-white/[0.08] px-6 py-3.5 transition-all">
      <div className="max-w-7xl mx-auto flex items-center justify-between">
        
        {/* Brand Logo & Tagline */}
        <div className="flex items-center gap-3.5 cursor-pointer" onClick={() => onNavigate(1)}>
          <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-champagne via-champagne-light to-champagne-dark p-0.5 flex items-center justify-center shadow-lg shadow-champagne/10">
            <div className="w-full h-full bg-[#0E1015] rounded-[7px] flex items-center justify-center">
              <span className="font-editorial text-champagne font-bold text-lg leading-none">C</span>
            </div>
          </div>
          <div>
            <div className="flex items-center gap-2">
              <span className="font-sans font-bold tracking-tight text-white text-base">CounterLook</span>
              <span className="text-[10px] font-mono tracking-wider uppercase px-2 py-0.5 rounded-full bg-champagne/10 text-champagne border border-champagne/20">
                Agentic VTO
              </span>
            </div>
            <p className="text-[11px] text-slate-400 font-medium hidden sm:block">
              Counterfactual Visual Simulation & Decision Engine
            </p>
          </div>
        </div>

        {/* Step Progress Breadcrumb */}
        <nav className="hidden md:flex items-center gap-1.5 bg-surface/80 p-1 rounded-xl border border-white/[0.06]">
          <button
            onClick={() => onNavigate(1)}
            className={`flex items-center gap-2 px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-all ${
              currentScreen === 1
                ? 'bg-champagne/15 text-champagne border border-champagne/30'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            <span className="w-4 h-4 rounded-full bg-white/10 flex items-center justify-center text-[10px]">1</span>
            Intent & Garment
          </button>

          <span className="text-slate-600 text-xs">→</span>

          <button
            onClick={() => onNavigate(2)}
            disabled={currentScreen < 2}
            className={`flex items-center gap-2 px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-all ${
              currentScreen === 2
                ? 'bg-champagne/15 text-champagne border border-champagne/30'
                : currentScreen > 2
                ? 'text-slate-300 hover:text-white'
                : 'text-slate-600 cursor-not-allowed'
            }`}
          >
            <span className="w-4 h-4 rounded-full bg-white/10 flex items-center justify-center text-[10px]">2</span>
            Simulation Lab
          </button>

          <span className="text-slate-600 text-xs">→</span>

          <button
            onClick={() => onNavigate(3)}
            disabled={currentScreen < 3}
            className={`flex items-center gap-2 px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-all ${
              currentScreen === 3
                ? 'bg-emerald-500/15 text-emerald-400 border border-emerald-500/30'
                : 'text-slate-600 cursor-not-allowed'
            }`}
          >
            <span className="w-4 h-4 rounded-full bg-white/10 flex items-center justify-center text-[10px]">3</span>
            Proven Better
          </button>
        </nav>

        {/* YouCam Engine Status & Reset CTA */}
        <div className="flex items-center gap-3">
          <div className="hidden lg:flex items-center gap-2 px-3 py-1.5 rounded-lg bg-surface border border-white/[0.06] text-[11px] font-mono text-slate-300">
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
            <span>YouCam VTO v2.4</span>
          </div>

          <button
            onClick={onReset}
            disabled={isSimulating}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-medium text-slate-400 hover:text-white hover:bg-white/[0.05] border border-white/[0.08] transition-all"
            title="Reset to initial demo state"
          >
            <RefreshCw className={`w-3.5 h-3.5 ${isSimulating ? 'animate-spin' : ''}`} />
            <span className="hidden sm:inline">Reset Demo</span>
          </button>
        </div>

      </div>
    </header>
  );
};
