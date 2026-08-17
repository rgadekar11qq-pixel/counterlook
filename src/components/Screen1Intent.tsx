import React from 'react';
import { 
  Briefcase, Heart, Sparkles, Presentation, Sliders, 
  ArrowRight, ShieldCheck, Check, User, Layers
} from 'lucide-react';
import { UserContext, CatalogProduct } from '../types';

interface Screen1IntentProps {
  context: UserContext;
  onUpdateContext: (updated: Partial<UserContext>) => void;
  products: CatalogProduct[];
  selectedProductId: string;
  onSelectProduct: (id: string) => void;
  onStartSimulation: () => void;
  isSimulating: boolean;
}

export const Screen1Intent: React.FC<Screen1IntentProps> = ({
  context,
  onUpdateContext,
  products,
  selectedProductId,
  onSelectProduct,
  onStartSimulation,
  isSimulating
}) => {
  const occasions = [
    { id: 'job_interview', label: 'Job Interview', icon: Briefcase, desc: 'Professional interview and executive meetings' },
    { id: 'presentation', label: 'Presentation', icon: Presentation, desc: 'Keynote and boardroom presentations' },
    { id: 'wedding', label: 'Wedding', icon: Sparkles, desc: 'Formal and semi-formal ceremonies' },
    { id: 'date', label: 'Date', icon: Heart, desc: 'Social evenings and dinners' },
    { id: 'custom', label: 'Custom', icon: Sliders, desc: 'Custom intent parameters' },
  ];

  const handleGoalChange = (key: keyof typeof context.goals, val: number) => {
    onUpdateContext({
      goals: {
        ...context.goals,
        [key]: val
      }
    });
  };

  const selectedProduct = products.find(p => p.id === selectedProductId) || products[0];

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 py-8 space-y-10 animate-fade-in">
      
      {/* Editorial Hero Header */}
      <div className="relative rounded-3xl p-8 sm:p-12 overflow-hidden bg-gradient-to-br from-[#12141C] via-[#101217] to-[#0A0B0E] border border-white/[0.08] shadow-2xl">
        <div className="absolute top-0 right-0 w-96 h-96 bg-champagne/10 rounded-full blur-3xl pointer-events-none" />
        
        <div className="relative z-10 max-w-3xl">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-champagne/10 border border-champagne/20 mb-4">
            <Sparkles className="w-3.5 h-3.5 text-champagne" />
            <span className="text-xs font-mono font-semibold uppercase tracking-wider text-champagne">
              Agentic Counterfactual Visual Simulation
            </span>
          </div>

          <h1 className="font-editorial text-4xl sm:text-5xl lg:text-6xl text-white font-normal tracking-tight leading-[1.1] mb-5">
            See the choice <br />
            <span className="italic font-light text-champagne">before you buy.</span>
          </h1>

          <p className="text-base sm:text-lg text-slate-300 font-light leading-relaxed mb-6">
            CounterLook uses virtual try-on and agentic counterfactual reasoning to test an outfit, 
            identify the main visual trade-off, and prove a better alternative.
          </p>

          <div className="flex flex-wrap items-center gap-4 text-xs font-mono text-slate-400">
            <span className="flex items-center gap-1.5 bg-white/[0.04] px-3 py-1.5 rounded-lg border border-white/[0.05]">
              <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" />
              Deterministic Simulation Engine
            </span>
            <span className="flex items-center gap-1.5 bg-white/[0.04] px-3 py-1.5 rounded-lg border border-white/[0.05]">
              <Layers className="w-3.5 h-3.5 text-champagne" />
              Powered by YouCam Apparel VTO
            </span>
          </div>
        </div>
      </div>

      {/* Main Form Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        
        {/* Left Column: Occasion & Goals (7 cols) */}
        <div className="lg:col-span-7 space-y-8">
          
          {/* Section 1: Occasion */}
          <div className="bg-surface rounded-2xl p-6 border border-white/[0.08]">
            <div className="flex items-center justify-between mb-4">
              <div>
                <span className="text-[11px] font-mono uppercase tracking-widest text-champagne block mb-1">
                  Step 01
                </span>
                <h3 className="font-sans font-bold text-white text-lg">What are you dressing for?</h3>
              </div>
              <span className="text-xs font-mono text-slate-400">Demo Default: Interview</span>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              {occasions.map(occ => {
                const isSelected = context.occasion === occ.id;
                const Icon = occ.icon;

                return (
                  <div
                    key={occ.id}
                    onClick={() => onUpdateContext({ occasion: occ.id, occasion_label: occ.label })}
                    className={`p-4 rounded-xl cursor-pointer transition-all duration-200 border ${
                      isSelected
                        ? 'bg-champagne/10 border-champagne/40 shadow-lg shadow-champagne/5 ring-1 ring-champagne/30'
                        : 'bg-[#181B22] border-white/[0.06] hover:border-white/[0.15] hover:bg-surface-elevated'
                    }`}
                  >
                    <div className="flex items-center justify-between mb-2">
                      <div className={`p-2 rounded-lg ${isSelected ? 'bg-champagne text-black' : 'bg-white/10 text-slate-300'}`}>
                        <Icon className="w-4 h-4" />
                      </div>
                      {isSelected && <Check className="w-4 h-4 text-champagne" />}
                    </div>
                    <h4 className="font-sans font-bold text-white text-sm mb-0.5">{occ.label}</h4>
                    <p className="text-xs text-slate-400 leading-snug">{occ.desc}</p>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Section 2: Goals */}
          <div className="bg-surface rounded-2xl p-6 border border-white/[0.08]">
            <div className="flex items-center justify-between mb-4">
              <div>
                <span className="text-[11px] font-mono uppercase tracking-widest text-champagne block mb-1">
                  Step 02
                </span>
                <h3 className="font-sans font-bold text-white text-lg">What do you want to project?</h3>
              </div>
              <span className="text-xs font-mono text-slate-400">Target Vector</span>
            </div>

            <div className="space-y-4">
              
              {/* Professional */}
              <div>
                <div className="flex justify-between text-xs mb-1.5">
                  <span className="font-bold text-white">
                    Professional <span className="text-[10px] font-normal text-slate-400">(Authority & Formality)</span>
                  </span>
                  <span className="font-mono text-champagne font-bold">{Math.round(context.goals.professional * 100)}%</span>
                </div>
                <input
                  type="range"
                  min="0"
                  max="1"
                  step="0.05"
                  value={context.goals.professional}
                  onChange={(e) => handleGoalChange('professional', parseFloat(e.target.value))}
                  className="w-full h-2 bg-black/40 rounded-lg appearance-none cursor-pointer"
                />
              </div>

              {/* Approachable */}
              <div>
                <div className="flex justify-between text-xs mb-1.5">
                  <span className="font-bold text-white">
                    Approachable <span className="text-[10px] font-normal text-slate-400">(Warmth & Openness)</span>
                  </span>
                  <span className="font-mono text-champagne font-bold">{Math.round(context.goals.approachable * 100)}%</span>
                </div>
                <input
                  type="range"
                  min="0"
                  max="1"
                  step="0.05"
                  value={context.goals.approachable}
                  onChange={(e) => handleGoalChange('approachable', parseFloat(e.target.value))}
                  className="w-full h-2 bg-black/40 rounded-lg appearance-none cursor-pointer"
                />
              </div>

              {/* Confident */}
              <div>
                <div className="flex justify-between text-xs mb-1.5">
                  <span className="font-semibold text-slate-200">Confident</span>
                  <span className="font-mono text-slate-300">{Math.round(context.goals.confidence * 100)}%</span>
                </div>
                <input
                  type="range"
                  min="0"
                  max="1"
                  step="0.05"
                  value={context.goals.confidence}
                  onChange={(e) => handleGoalChange('confidence', parseFloat(e.target.value))}
                  className="w-full h-1.5 bg-black/40 rounded-lg appearance-none cursor-pointer opacity-80"
                />
              </div>

              {/* Creative & Minimal */}
              <div className="grid grid-cols-2 gap-4 pt-2">
                <div>
                  <div className="flex justify-between text-[11px] mb-1">
                    <span className="text-slate-300">Creative</span>
                    <span className="font-mono text-slate-400">{Math.round(context.goals.creativity * 100)}%</span>
                  </div>
                  <input
                    type="range"
                    min="0"
                    max="1"
                    step="0.05"
                    value={context.goals.creativity}
                    onChange={(e) => handleGoalChange('creativity', parseFloat(e.target.value))}
                    className="w-full h-1.5 bg-black/40 rounded-lg appearance-none cursor-pointer opacity-70"
                  />
                </div>

                <div>
                  <div className="flex justify-between text-[11px] mb-1">
                    <span className="text-slate-300">Minimal</span>
                    <span className="font-mono text-slate-400">{Math.round(context.goals.minimal * 100)}%</span>
                  </div>
                  <input
                    type="range"
                    min="0"
                    max="1"
                    step="0.05"
                    value={context.goals.minimal}
                    onChange={(e) => handleGoalChange('minimal', parseFloat(e.target.value))}
                    className="w-full h-1.5 bg-black/40 rounded-lg appearance-none cursor-pointer opacity-70"
                  />
                </div>
              </div>

            </div>
          </div>

          {/* Section 3: User Photo Profile */}
          <div className="bg-surface rounded-2xl p-6 border border-white/[0.08]">
            <div className="flex items-center justify-between mb-4">
              <div>
                <span className="text-[11px] font-mono uppercase tracking-widest text-champagne block mb-1">
                  Step 03
                </span>
                <h3 className="font-sans font-bold text-white text-base">User Photo Profile</h3>
              </div>
              <span className="text-xs font-mono text-slate-400">Demo User</span>
            </div>

            <div className="flex items-center gap-4 p-3 rounded-xl bg-[#181B22] border border-white/[0.08]">
              <img 
                src={context.user_photo_url} 
                alt="Demo User" 
                className="w-14 h-14 rounded-xl object-cover bg-black border border-white/10" 
              />
              <div className="flex-1">
                <h4 className="font-sans font-bold text-white text-sm">Demo User Profile</h4>
                <p className="text-xs text-slate-400">Calibrated for YouCam Apparel Try-On Simulation</p>
              </div>
              <div className="px-2.5 py-1 rounded-md bg-white/[0.05] text-[10px] font-mono text-slate-300 border border-white/10">
                Ready
              </div>
            </div>
          </div>

        </div>

        {/* Right Column: Starting Garment Selection & Simulation Launcher (5 cols) */}
        <div className="lg:col-span-5 space-y-6">
          <div className="bg-surface rounded-2xl p-6 border border-white/[0.08] sticky top-20">
            <div className="flex items-center justify-between mb-4">
              <div>
                <span className="text-[11px] font-mono uppercase tracking-widest text-champagne block mb-1">
                  Starting Look
                </span>
                <h3 className="font-sans font-bold text-white text-base">Choose Starting Look</h3>
              </div>
              <span className="text-xs font-mono text-champagne bg-champagne/10 px-2 py-0.5 rounded border border-champagne/20">
                Default Look
              </span>
            </div>

            {/* Selected Garment Big Card */}
            <div className="rounded-2xl overflow-hidden bg-black/40 border border-white/[0.1] mb-5">
              <div className="relative aspect-[4/3] w-full overflow-hidden bg-[#181B22]">
                <img
                  src={selectedProduct.image_url}
                  alt={selectedProduct.name}
                  className="w-full h-full object-cover"
                />
                <div className="absolute top-3 left-3 bg-black/80 backdrop-blur-md px-2.5 py-1 rounded-md text-[10px] font-mono text-champagne border border-champagne/20">
                  {selectedProduct.brand}
                </div>
                <div className="absolute bottom-3 right-3 bg-black/80 backdrop-blur-md px-2.5 py-1 rounded-md text-xs font-mono font-bold text-white border border-white/10">
                  ${selectedProduct.price}
                </div>
              </div>

              <div className="p-4">
                <h4 className="font-sans font-bold text-white text-base mb-1">
                  {selectedProduct.name}
                </h4>
                <p className="text-xs text-slate-400 leading-relaxed mb-3">
                  {selectedProduct.description}
                </p>

                <div className="flex flex-wrap gap-1.5">
                  {selectedProduct.style_tags.map(tag => (
                    <span key={tag} className="text-[10px] font-mono px-2 py-0.5 rounded bg-white/[0.05] text-slate-300 border border-white/[0.06]">
                      {tag}
                    </span>
                  ))}
                </div>
              </div>
            </div>

            {/* Quick Catalog Selector */}
            <div className="space-y-2 mb-6">
              <span className="text-[10px] font-mono uppercase tracking-wider text-slate-400 block">
                Or select alternative starting look:
              </span>
              <div className="grid grid-cols-2 gap-2">
                {products.slice(0, 4).map(p => (
                  <button
                    key={p.id}
                    onClick={() => onSelectProduct(p.id)}
                    className={`p-2 rounded-lg text-left text-xs transition-all border flex items-center gap-2 ${
                      selectedProductId === p.id
                        ? 'bg-champagne/15 border-champagne/40 text-champagne'
                        : 'bg-white/[0.02] border-white/[0.06] text-slate-300 hover:bg-white/[0.05]'
                    }`}
                  >
                    <img src={p.image_url} alt="" className="w-8 h-8 rounded object-cover bg-black flex-shrink-0" />
                    <span className="truncate font-medium">{p.name.split(' ')[0]} {p.name.split(' ')[1]}</span>
                  </button>
                ))}
              </div>
            </div>

            {/* Primary Hero Action Button */}
            <button
              onClick={onStartSimulation}
              disabled={isSimulating}
              className="w-full py-4 px-6 rounded-xl bg-gradient-to-r from-champagne via-champagne-light to-champagne text-black font-sans font-bold text-sm tracking-wide uppercase flex items-center justify-center gap-3 shadow-xl shadow-champagne/20 hover:shadow-champagne/30 hover:scale-[1.01] active:scale-[0.99] transition-all disabled:opacity-50 disabled:cursor-not-allowed group"
            >
              <span>{isSimulating ? 'Simulating Look...' : 'Simulate My Look'}</span>
              <ArrowRight className="w-4 h-4 transition-transform group-hover:translate-x-1" />
            </button>

            <p className="text-center text-[11px] text-slate-500 font-mono mt-3">
              Powered by YouCam Apparel Virtual Try-On
            </p>
          </div>
        </div>

      </div>

    </div>
  );
};
