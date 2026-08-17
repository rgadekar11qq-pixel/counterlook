import React, { useState, useEffect } from 'react';
import { 
  CheckCircle2, AlertTriangle, Sparkles, ArrowRight, Zap, 
  RotateCcw, Eye, ZoomIn, Info, ShieldCheck, Layers, Check
} from 'lucide-react';
import { SimulationResult, CounterfactualResult, CandidateEvaluation } from '../types';
import { ScoreDial } from './ScoreDial';
import { CandidateCard } from './CandidateCard';
import { AgentTimeline, TimelineStep } from './AgentTimeline';
import confetti from 'canvas-confetti';

interface Screen2LabProps {
  simulation: SimulationResult;
  counterfactual: CounterfactualResult | null;
  isRunningCounterfactual: boolean;
  onRunCounterfactual: () => void;
  onProceedToProof: () => void;
}

export const Screen2Lab: React.FC<Screen2LabProps> = ({
  simulation,
  counterfactual,
  isRunningCounterfactual,
  onRunCounterfactual,
  onProceedToProof
}) => {
  const [activeTab, setActiveTab] = useState<'baseline' | 'counterfactual'>('baseline');
  const [selectedCandidate, setSelectedCandidate] = useState<CandidateEvaluation | null>(null);
  const [activePreviewImage, setActivePreviewImage] = useState<string>(simulation.vto_image_url);
  const [isZoomed, setIsZoomed] = useState<boolean>(false);

  // Sync candidate winner
  useEffect(() => {
    if (counterfactual) {
      setActiveTab('counterfactual');
      setSelectedCandidate(counterfactual.winning_candidate);
      setActivePreviewImage(counterfactual.winning_candidate.vto_image_url);

      try {
        confetti({
          particleCount: 35,
          spread: 50,
          origin: { y: 0.7 },
          colors: ['#C8A87D', '#10B981', '#FFFFFF']
        });
      } catch (e) {}
    } else {
      setActivePreviewImage(simulation.vto_image_url);
    }
  }, [counterfactual, simulation]);

  // Handle candidate selection click
  const handleSelectCandidate = (cand: CandidateEvaluation) => {
    setSelectedCandidate(cand);
    setActivePreviewImage(cand.vto_image_url);
  };

  const agentSteps: TimelineStep[] = [
    { id: '1', title: 'Understand Intent', agent: 'Context Agent', description: `Decoded ${simulation.context.occasion_label} goal vector.`, status: 'completed' },
    { id: '2', title: 'Simulate', agent: 'YouCam Engine', description: 'Generated baseline virtual try-on render.', status: 'completed' },
    { id: '3', title: 'Evaluate', agent: 'Decision Agent', description: 'Calculated visual decision score (68/100).', status: 'completed' },
    { id: '4', title: 'Diagnose Friction', agent: 'Decision Agent', description: 'Identified rigid silhouette bottleneck.', status: isRunningCounterfactual || counterfactual ? 'completed' : 'active' },
    { id: '5', title: 'Formulate Hypothesis', agent: 'Counterfactual Agent', description: 'Preserve formal authority while reducing rigidity.', status: counterfactual ? 'completed' : (isRunningCounterfactual ? 'active' : 'pending') },
    { id: '6', title: 'Test Alternatives', agent: 'YouCam Engine', description: 'Simulating 3 candidate product variations.', status: counterfactual ? 'completed' : 'pending' },
    { id: '7', title: 'Compare', agent: 'Decision Agent', description: 'Evaluating candidate trade-offs (73 vs 89 vs 79).', status: counterfactual ? 'completed' : 'pending' },
    { id: '8', title: 'Select Winner', agent: 'Counterfactual Agent', description: 'Selected Alternative B (+21 point gain).', status: counterfactual ? 'completed' : 'pending' }
  ];

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 py-6 space-y-6 animate-fade-in">
      
      {/* Top Header Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 bg-surface p-4 rounded-2xl border border-white/[0.08]">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h2 className="font-sans font-bold text-white text-lg">CounterLook Lab</h2>
            <span className="text-[10px] font-mono uppercase bg-champagne/10 text-champagne px-2 py-0.5 rounded border border-champagne/20">
              Visual Simulation Lab
            </span>
          </div>
          <p className="text-xs text-slate-400">
            Occasion: <strong className="text-white">{simulation.context.occasion_label}</strong> • Goal: <strong className="text-white">Professional + Approachable</strong>
          </p>
        </div>

        {/* View Mode Pills */}
        <div className="flex items-center gap-2 bg-black/40 p-1.5 rounded-xl border border-white/[0.06]">
          <button
            onClick={() => {
              setActiveTab('baseline');
              setActivePreviewImage(simulation.vto_image_url);
            }}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${
              activeTab === 'baseline'
                ? 'bg-champagne/15 text-champagne border border-champagne/30 shadow-sm'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            Baseline Look (68)
          </button>

          {counterfactual && (
            <button
              onClick={() => {
                setActiveTab('counterfactual');
                if (selectedCandidate) setActivePreviewImage(selectedCandidate.vto_image_url);
              }}
              className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all flex items-center gap-1.5 ${
                activeTab === 'counterfactual'
                  ? 'bg-emerald-500/15 text-emerald-400 border border-emerald-500/30 shadow-sm'
                  : 'text-slate-400 hover:text-white'
              }`}
            >
              <Sparkles className="w-3 h-3 text-emerald-400" />
              Counterfactual Candidates (89)
            </button>
          )}
        </div>
      </div>

      {/* Mini Orchestration Timeline Bar */}
      <AgentTimeline
        steps={agentSteps}
        currentStepIndex={isRunningCounterfactual ? 5 : (counterfactual ? 7 : 3)}
        isCompact={true}
      />

      {/* 3-Column Lab Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        
        {/* LEFT COLUMN: Context & Product Information (3 cols) */}
        <div className="lg:col-span-3 space-y-5">
          
          {/* Target Profile Card */}
          <div className="bg-surface rounded-2xl p-5 border border-white/[0.08]">
            <span className="text-[10px] font-mono uppercase tracking-wider text-champagne block mb-3">
              Target Goals
            </span>

            <div className="space-y-3 text-xs">
              <div>
                <div className="flex justify-between text-slate-300 mb-1">
                  <span>Professional</span>
                  <span className="font-mono text-champagne font-bold">{Math.round(simulation.context.goals.professional * 100)}%</span>
                </div>
                <div className="w-full bg-black/40 h-1.5 rounded-full overflow-hidden">
                  <div className="h-full bg-champagne rounded-full" style={{ width: `${simulation.context.goals.professional * 100}%` }} />
                </div>
              </div>

              <div>
                <div className="flex justify-between text-slate-300 mb-1">
                  <span>Approachable</span>
                  <span className="font-mono text-champagne font-bold">{Math.round(simulation.context.goals.approachable * 100)}%</span>
                </div>
                <div className="w-full bg-black/40 h-1.5 rounded-full overflow-hidden">
                  <div className="h-full bg-champagne rounded-full" style={{ width: `${simulation.context.goals.approachable * 100}%` }} />
                </div>
              </div>

              <div>
                <div className="flex justify-between text-slate-300 mb-1">
                  <span>Confidence</span>
                  <span className="font-mono text-slate-300">{Math.round(simulation.context.goals.confidence * 100)}%</span>
                </div>
                <div className="w-full bg-black/40 h-1.5 rounded-full overflow-hidden">
                  <div className="h-full bg-white/40 rounded-full" style={{ width: `${simulation.context.goals.confidence * 100}%` }} />
                </div>
              </div>
            </div>
          </div>

          {/* Product Info */}
          <div className="bg-surface rounded-2xl p-5 border border-white/[0.08]">
            <span className="text-[10px] font-mono uppercase tracking-wider text-slate-400 block mb-2">
              Product Information
            </span>

            <div className="space-y-3 text-xs">
              <div className="p-3 bg-black/30 rounded-xl border border-white/[0.04]">
                <p className="text-[10px] font-mono text-champagne uppercase">{simulation.product.brand}</p>
                <h4 className="font-sans font-bold text-white text-sm mb-1">{simulation.product.name}</h4>
                <p className="text-slate-400 text-[11px] leading-relaxed">{simulation.product.fabric}</p>
              </div>

              <div className="grid grid-cols-2 gap-2 text-[11px] font-mono">
                <div className="p-2 rounded-lg bg-white/[0.02] border border-white/[0.05]">
                  <span className="text-slate-500 block text-[10px]">SILHOUETTE</span>
                  <span className="text-slate-200 font-medium capitalize">{simulation.product.silhouette.replace('_', ' ')}</span>
                </div>
                <div className="p-2 rounded-lg bg-white/[0.02] border border-white/[0.05]">
                  <span className="text-slate-500 block text-[10px]">COLOR</span>
                  <span className="text-slate-200 font-medium">{simulation.product.color}</span>
                </div>
              </div>
            </div>
          </div>

        </div>

        {/* CENTER COLUMN: Large Focal YouCam Try-On Viewport (5 cols) */}
        <div className="lg:col-span-5 flex flex-col items-center">
          <div className="w-full relative rounded-3xl overflow-hidden bg-black border border-white/[0.12] shadow-2xl group">
            
            {/* Try-On Viewport Header Tag */}
            <div className="absolute top-4 left-4 right-4 z-20 flex items-center justify-between pointer-events-none">
              <div className="bg-black/80 backdrop-blur-md px-3 py-1 rounded-full border border-white/10 text-[10px] font-mono text-slate-300 uppercase tracking-wider">
                YouCam Virtual Try-On
              </div>

              <div className="bg-black/80 backdrop-blur-md px-2.5 py-1 rounded-full border border-white/10 text-[10px] font-mono text-champagne">
                Visual Simulation
              </div>
            </div>

            {/* Main Visual Try-On Render */}
            <div className="relative aspect-[4/5] w-full overflow-hidden bg-[#0D0E12] flex items-center justify-center">
              <img
                src={activePreviewImage}
                alt="YouCam Virtual Try-On Result"
                className={`w-full h-full object-cover transition-all duration-500 ${
                  isZoomed ? 'scale-125' : 'scale-100'
                }`}
              />

              {/* Bottom Result Label */}
              <div className="absolute bottom-4 left-4 z-20 bg-black/85 backdrop-blur-md px-3.5 py-1.5 rounded-xl border border-white/10 flex items-center gap-2">
                <span className="text-xs font-mono text-white">
                  {activeTab === 'baseline' ? 'Baseline: Structured Black Blazer (68)' : `Alternative ${selectedCandidate?.candidate_id === 'prod_softer_structured_blazer' ? 'B (Winner: 89)' : 'Candidate'}`}
                </span>
              </div>

              {/* Zoom toggle button */}
              <button
                onClick={() => setIsZoomed(!isZoomed)}
                className="absolute bottom-4 right-4 z-20 p-2 rounded-xl bg-black/80 backdrop-blur-md border border-white/10 text-slate-300 hover:text-white transition-all"
                title="Toggle zoom"
              >
                <ZoomIn className="w-4 h-4" />
              </button>
            </div>

          </div>

          <p className="text-[11px] font-mono text-slate-500 mt-2 text-center">
            YouCam Apparel Simulation Layer
          </p>
        </div>

        {/* RIGHT COLUMN: AI Reasoning & Simulation Intelligence (4 cols) */}
        <div className="lg:col-span-4 space-y-5">
          
          {/* Visual Decision Score Card */}
          <div className="bg-surface rounded-2xl p-6 border border-white/[0.08] relative overflow-hidden">
            <div className="flex items-center justify-between mb-3">
              <span className="text-[11px] font-mono uppercase tracking-widest text-champagne font-bold">
                VISUAL DECISION SCORE
              </span>
              <span className="text-xs font-mono text-slate-400">AI-Derived</span>
            </div>

            <ScoreDial
              score={activeTab === 'counterfactual' && selectedCandidate ? selectedCandidate.score : simulation.total_score}
              label={activeTab === 'counterfactual' && selectedCandidate?.is_winner ? 'Counterfactual Score' : 'Visual Decision Score'}
              sublabel="AI-derived visual alignment based on goal, occasion, product attributes, and simulated appearance."
              size="lg"
              showDelta={activeTab === 'counterfactual' && selectedCandidate?.score_delta! > 0}
              delta={selectedCandidate?.score_delta}
            />

            {/* Sub-signals breakdown */}
            <div className="grid grid-cols-3 gap-2 mt-5 pt-4 border-t border-white/[0.06] text-center font-mono">
              <div className="bg-black/30 p-2 rounded-xl border border-white/[0.04]">
                <span className="text-[10px] text-slate-400 block">PROFESSIONAL</span>
                <strong className="text-sm text-white">
                  {activeTab === 'counterfactual' && selectedCandidate ? selectedCandidate.professional_score : simulation.breakdown.professional_score}
                </strong>
              </div>
              <div className="bg-black/30 p-2 rounded-xl border border-white/[0.04]">
                <span className="text-[10px] text-slate-400 block">APPROACHABLE</span>
                <strong className={`text-sm ${
                  activeTab === 'counterfactual' && selectedCandidate?.approachable_score! >= 85 ? 'text-emerald-400' : 'text-amber-400'
                }`}>
                  {activeTab === 'counterfactual' && selectedCandidate ? selectedCandidate.approachable_score : simulation.breakdown.approachable_score}
                </strong>
              </div>
              <div className="bg-black/30 p-2 rounded-xl border border-white/[0.04]">
                <span className="text-[10px] text-slate-400 block">COHERENCE</span>
                <strong className="text-sm text-white">
                  {simulation.breakdown.visual_coherence_score}
                </strong>
              </div>
            </div>
          </div>

          {/* PRIMARY ISSUE Diagnostic Card */}
          <div className="bg-gradient-to-br from-[#1C1418] to-[#141217] rounded-2xl p-5 border border-rose-500/30">
            <div className="flex items-center gap-2 mb-2">
              <AlertTriangle className="w-4 h-4 text-rose-400" />
              <h4 className="font-sans font-bold text-rose-300 text-xs uppercase tracking-wider">
                Primary Issue
              </h4>
            </div>

            <p className="font-sans font-semibold text-white text-sm leading-snug mb-2">
              "{simulation.diagnosis.primary_issue}"
            </p>
            <p className="text-xs text-slate-300 leading-relaxed mb-4">
              {simulation.diagnosis.explanation}
            </p>

            {/* Supporting Signals List */}
            <div className="space-y-1.5 border-t border-white/[0.08] pt-3">
              {simulation.diagnosis.signals.map((sig, i) => (
                <div key={i} className="flex items-start gap-2 text-xs">
                  {sig.status === 'pass' ? (
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400 mt-0.5 flex-shrink-0" />
                  ) : (
                    <AlertTriangle className="w-3.5 h-3.5 text-rose-400 mt-0.5 flex-shrink-0" />
                  )}
                  <span className={sig.status === 'pass' ? 'text-slate-300' : 'text-rose-200 font-medium'}>
                    {sig.label}: <span className="text-slate-400 font-normal">{sig.detail}</span>
                  </span>
                </div>
              ))}
            </div>
          </div>

          {/* RUN COUNTERFACTUAL CTA / PROCEED TO PROOF */}
          {!counterfactual ? (
            <button
              onClick={onRunCounterfactual}
              disabled={isRunningCounterfactual}
              className="w-full py-4 px-6 rounded-2xl bg-gradient-to-r from-champagne via-champagne-light to-champagne text-black font-sans font-bold text-sm tracking-wider uppercase flex items-center justify-center gap-3 shadow-2xl shadow-champagne/30 hover:scale-[1.02] active:scale-[0.98] transition-all disabled:opacity-50 group"
            >
              <Zap className="w-4 h-4 fill-black" />
              <span>{isRunningCounterfactual ? 'Testing Alternatives...' : 'Run Counterfactual'}</span>
              <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
            </button>
          ) : (
            <button
              onClick={onProceedToProof}
              className="w-full py-4 px-6 rounded-2xl bg-gradient-to-r from-emerald-500 via-teal-400 to-emerald-500 text-black font-sans font-bold text-sm tracking-wider uppercase flex items-center justify-center gap-3 shadow-2xl shadow-emerald-500/25 hover:scale-[1.02] active:scale-[0.98] transition-all group"
            >
              <Sparkles className="w-4 h-4 fill-black" />
              <span>View Final Proof & Decision (+21)</span>
              <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
            </button>
          )}

        </div>

      </div>

      {/* COUNTERFACTUAL CANDIDATES EXPLORATION SECTION */}
      {counterfactual && (
        <div className="bg-surface rounded-3xl p-6 sm:p-8 border border-emerald-500/30 mt-8 space-y-6 shadow-2xl">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-white/[0.08]">
            <div>
              <div className="flex items-center gap-2 mb-1">
                <span className="text-xs font-mono font-bold uppercase tracking-wider text-emerald-400 bg-emerald-500/10 px-2.5 py-1 rounded-md border border-emerald-500/20">
                  Counterfactual Simulation
                </span>
              </div>
              <h3 className="font-editorial text-2xl text-white font-normal">
                What would happen if we changed the weak point?
              </h3>
            </div>

            {/* Score Delta Chip */}
            <div className="flex items-center gap-3 bg-black/60 px-4 py-2.5 rounded-2xl border border-white/10">
              <div className="text-right">
                <span className="text-[10px] font-mono uppercase text-slate-400 block">Baseline vs Winner</span>
                <span className="text-xs font-mono text-slate-300">68 → <strong className="text-emerald-400 text-base">89</strong></span>
              </div>
              <div className="bg-emerald-500 text-black text-xs font-mono font-extrabold px-3 py-1.5 rounded-xl shadow-lg">
                +21 IMPROVEMENT
              </div>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="p-3.5 rounded-xl bg-black/30 border border-white/[0.05] text-xs text-slate-300">
              <strong className="text-rose-400 font-mono uppercase text-[11px] block mb-0.5">Current Issue:</strong>
              Rigid silhouette reduces approachability
            </div>
            <div className="p-3.5 rounded-xl bg-black/30 border border-white/[0.05] text-xs text-slate-300">
              <strong className="text-emerald-400 font-mono uppercase text-[11px] block mb-0.5">Agent Plan / Hypothesis:</strong>
              "Preserve professionalism while increasing approachability."
            </div>
          </div>

          {/* 3 Candidates Grid */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
            {counterfactual.candidates.map((cand, idx) => (
              <CandidateCard
                key={cand.candidate_id}
                candidate={cand}
                isSelected={selectedCandidate?.candidate_id === cand.candidate_id}
                onSelect={() => handleSelectCandidate(cand)}
                index={idx}
              />
            ))}
          </div>

        </div>
      )}

    </div>
  );
};
