import React, { useState } from 'react';
import { 
  Sparkles, Check, ArrowRight, RotateCcw, ShieldCheck, 
  Layers, ArrowLeftRight, Download, Share2, Award, Zap 
} from 'lucide-react';
import { SimulationResult, CounterfactualResult } from '../types';

interface Screen3ProofProps {
  simulation: SimulationResult;
  counterfactual: CounterfactualResult;
  onChooseLook: () => void;
  onCompareAgain: () => void;
  onReset: () => void;
}

export const Screen3Proof: React.FC<Screen3ProofProps> = ({
  simulation,
  counterfactual,
  onChooseLook,
  onCompareAgain,
  onReset
}) => {
  const [sliderPos, setSliderPos] = useState<number>(50);
  const [isCopied, setIsCopied] = useState<boolean>(false);

  const winning = counterfactual.winning_candidate;

  const handleShareDossier = () => {
    navigator.clipboard.writeText(
      `CounterLook Visual Simulation Dossier:\nOriginal Look: 68/100\nCounterLook Recommended: 89/100 (+21 Gain)\nSolution: Preserved formality while softening shoulder silhouette.\nPowered by YouCam Virtual Try-On.`
    );
    setIsCopied(true);
    setTimeout(() => setIsCopied(false), 2000);
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 py-8 space-y-10 animate-fade-in">
      
      {/* Header Banner */}
      <div className="text-center max-w-3xl mx-auto space-y-3">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/30 text-emerald-400 text-xs font-mono font-bold uppercase tracking-wider">
          <Award className="w-3.5 h-3.5" />
          Counterfactual Verification Complete
        </div>

        <h1 className="font-editorial text-4xl sm:text-5xl text-white font-normal tracking-tight">
          Proven Better.
        </h1>

        <p className="text-sm sm:text-base text-slate-300 font-light">
          "CounterLook doesn't just recommend a look. It tests alternatives on you, finds the visual trade-off, and proves a better choice."
        </p>
      </div>

      {/* Side-by-Side Visual Proof Viewport */}
      <div className="bg-surface rounded-3xl p-6 sm:p-8 border border-white/[0.1] shadow-2xl relative">
        
        {/* Center Gain Badge floating */}
        <div className="hidden md:flex absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 z-30 flex-col items-center">
          <div className="w-16 h-16 rounded-2xl bg-emerald-500 text-black flex flex-col items-center justify-center font-mono font-extrabold shadow-2xl shadow-emerald-500/40 ring-4 ring-[#12141A] animate-bounce">
            <span className="text-xs leading-none">GAIN</span>
            <span className="text-xl leading-none">+{counterfactual.improvement_delta}</span>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 items-stretch">
          
          {/* Left: Original Baseline */}
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <div>
                <span className="text-[10px] font-mono uppercase tracking-wider text-slate-400">Baseline Choice</span>
                <h4 className="font-sans font-bold text-white text-base">{simulation.product.name}</h4>
              </div>
              <div className="bg-black/60 px-3 py-1 rounded-xl border border-white/10 font-mono text-xs font-bold text-slate-300">
                Score: <span className="text-amber-400 text-sm">{counterfactual.baseline_score}</span>/100
              </div>
            </div>

            <div className="relative aspect-[4/5] rounded-2xl overflow-hidden bg-black border border-white/[0.08] group">
              <img
                src={simulation.vto_image_url}
                alt="Baseline Look"
                className="w-full h-full object-cover"
              />
              <div className="absolute top-3 left-3 bg-black/80 backdrop-blur-md px-2.5 py-1 rounded-lg text-[10px] font-mono text-rose-300 border border-rose-500/20">
                ⚠ Over-Structured Rigid Barrier
              </div>
              <div className="absolute bottom-3 left-3 right-3 bg-black/85 backdrop-blur-md p-2.5 rounded-xl border border-white/10 text-[11px] text-slate-300 font-mono flex justify-between">
                <span>Prof: <strong>91</strong></span>
                <span>Appr: <strong className="text-rose-400">62</strong> (Deficit)</span>
                <span>Coherence: <strong>73</strong></span>
              </div>
            </div>
          </div>

          {/* Right: CounterLook Recommendation */}
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <div>
                <span className="text-[10px] font-mono uppercase tracking-wider text-emerald-400 font-bold">CounterLook Verified</span>
                <h4 className="font-sans font-bold text-white text-base">{winning.product.name}</h4>
              </div>
              <div className="bg-emerald-500/20 px-3 py-1 rounded-xl border border-emerald-500/40 font-mono text-xs font-bold text-emerald-400">
                Score: <span className="text-emerald-300 text-sm font-extrabold">{counterfactual.winning_score}</span>/100
              </div>
            </div>

            <div className="relative aspect-[4/5] rounded-2xl overflow-hidden bg-black border border-emerald-500/40 shadow-xl shadow-emerald-950/30 group">
              <img
                src={winning.vto_image_url}
                alt="CounterLook Recommendation"
                className="w-full h-full object-cover"
              />
              <div className="absolute top-3 left-3 bg-emerald-500 text-black px-2.5 py-1 rounded-lg text-[10px] font-mono font-bold uppercase tracking-wider shadow-md">
                ✓ Verified Optimal Fit
              </div>
              <div className="absolute bottom-3 left-3 right-3 bg-black/85 backdrop-blur-md p-2.5 rounded-xl border border-emerald-500/30 text-[11px] text-slate-300 font-mono flex justify-between">
                <span>Prof: <strong className="text-white">90</strong></span>
                <span>Appr: <strong className="text-emerald-400">86</strong> (+24)</span>
                <span>Coherence: <strong className="text-emerald-400">92</strong></span>
              </div>
            </div>
          </div>

        </div>
      </div>

      {/* Systematic Audit: CHANGED vs PRESERVED */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        
        {/* CHANGED Panel */}
        <div className="bg-surface rounded-2xl p-6 border border-white/[0.08]">
          <div className="flex items-center gap-2 mb-4">
            <div className="p-1.5 rounded-lg bg-champagne/10 text-champagne">
              <Zap className="w-4 h-4" />
            </div>
            <h3 className="font-sans font-bold text-white text-base uppercase tracking-wider text-xs">
              What We Changed
            </h3>
          </div>

          <ul className="space-y-2.5 text-xs text-slate-300">
            {counterfactual.changed_attributes.map((item, i) => (
              <li key={i} className="flex items-start gap-2 bg-black/30 p-2.5 rounded-xl border border-white/[0.04]">
                <span className="text-champagne font-bold">•</span>
                <span>{item}</span>
              </li>
            ))}
          </ul>
        </div>

        {/* PRESERVED Panel */}
        <div className="bg-surface rounded-2xl p-6 border border-white/[0.08]">
          <div className="flex items-center gap-2 mb-4">
            <div className="p-1.5 rounded-lg bg-emerald-500/10 text-emerald-400">
              <ShieldCheck className="w-4 h-4" />
            </div>
            <h3 className="font-sans font-bold text-white text-base uppercase tracking-wider text-xs">
              What We Preserved
            </h3>
          </div>

          <ul className="space-y-2.5 text-xs text-slate-300">
            {counterfactual.preserved_attributes.map((item, i) => (
              <li key={i} className="flex items-start gap-2 bg-black/30 p-2.5 rounded-xl border border-white/[0.04]">
                <Check className="w-3.5 h-3.5 text-emerald-400 mt-0.5 flex-shrink-0" />
                <span>{item}</span>
              </li>
            ))}
          </ul>
        </div>

      </div>

      {/* AI Rationalization Dossier */}
      <div className="bg-surface rounded-2xl p-6 border border-white/[0.08] space-y-3">
        <span className="text-[10px] font-mono uppercase tracking-widest text-champagne block">
          AI Simulation Dossier
        </span>
        <h4 className="font-sans font-bold text-white text-sm">Decision Engine Synthesis</h4>
        <p className="text-xs text-slate-300 leading-relaxed font-normal">
          {counterfactual.agent_reasoning}
        </p>
      </div>

      {/* Action Bar */}
      <div className="flex flex-col sm:flex-row items-center justify-between gap-4 pt-4 border-t border-white/[0.08]">
        <button
          onClick={onCompareAgain}
          className="w-full sm:w-auto px-6 py-3.5 rounded-xl bg-surface border border-white/[0.1] text-slate-300 hover:text-white hover:bg-surface-elevated font-sans font-semibold text-xs transition-all flex items-center justify-center gap-2"
        >
          <ArrowLeftRight className="w-4 h-4" />
          <span>Inspect Lab Again</span>
        </button>

        <div className="flex items-center gap-3 w-full sm:w-auto">
          <button
            onClick={handleShareDossier}
            className="px-5 py-3.5 rounded-xl bg-surface border border-white/[0.1] text-slate-300 hover:text-white font-sans font-semibold text-xs transition-all flex items-center justify-center gap-2"
          >
            <Share2 className="w-4 h-4" />
            <span>{isCopied ? 'Dossier Copied!' : 'Copy Dossier'}</span>
          </button>

          <button
            onClick={onChooseLook}
            className="w-full sm:w-auto px-8 py-3.5 rounded-xl bg-gradient-to-r from-emerald-500 via-teal-400 to-emerald-500 text-black font-sans font-bold text-xs uppercase tracking-wider transition-all shadow-xl shadow-emerald-500/25 hover:scale-[1.02] active:scale-[0.98] flex items-center justify-center gap-2"
          >
            <Check className="w-4 h-4 stroke-[3]" />
            <span>Choose This Look (${winning.product.price})</span>
          </button>
        </div>
      </div>

    </div>
  );
};
