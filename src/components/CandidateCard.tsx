import React from 'react';
import { Trophy, ArrowUpRight, Check, Sparkles } from 'lucide-react';
import { CandidateEvaluation } from '../types';

interface CandidateCardProps {
  candidate: CandidateEvaluation;
  isSelected: boolean;
  onSelect: () => void;
  index: number;
}

export const CandidateCard: React.FC<CandidateCardProps> = ({
  candidate,
  isSelected,
  onSelect,
  index
}) => {
  const letters = ['A', 'B', 'C'];
  const letter = letters[index] || `${index + 1}`;
  const isWinner = candidate.is_winner;

  return (
    <div
      onClick={onSelect}
      className={`relative rounded-2xl p-4 transition-all duration-300 cursor-pointer overflow-hidden border ${
        isWinner
          ? 'bg-gradient-to-b from-[#182622] to-[#0F1815] border-emerald-500/50 shadow-xl shadow-emerald-950/40 ring-1 ring-emerald-500/30'
          : isSelected
          ? 'bg-surface-elevated border-champagne/40 shadow-lg'
          : 'bg-[#12141A] border-white/[0.08] hover:border-white/[0.2] hover:bg-surface-elevated'
      }`}
    >
      {/* Winner banner */}
      {isWinner && (
        <div className="absolute top-0 right-0 bg-gradient-to-l from-emerald-500 to-teal-400 text-black px-3 py-1 rounded-bl-xl flex items-center gap-1.5 shadow-md">
          <Trophy className="w-3.5 h-3.5 fill-black text-black" />
          <span className="text-[10px] font-mono font-extrabold uppercase tracking-wider">
            Optimal Alternative
          </span>
        </div>
      )}

      {/* Card Header */}
      <div className="flex items-center justify-between mb-3 mt-1">
        <div className="flex items-center gap-2">
          <span className={`w-6 h-6 rounded-md flex items-center justify-center font-mono font-bold text-xs ${
            isWinner
              ? 'bg-emerald-500 text-black'
              : 'bg-white/10 text-slate-300'
          }`}>
            {letter}
          </span>
          <span className="text-xs font-mono uppercase tracking-wider text-slate-400">
            Alternative {letter}
          </span>
        </div>

        {/* Score delta */}
        <div className="flex items-center gap-1.5">
          <span className={`font-mono font-extrabold text-xl ${
            isWinner ? 'text-emerald-400' : 'text-white'
          }`}>
            {candidate.score}
          </span>
          <span className="text-[10px] font-mono text-slate-500">/100</span>
          {candidate.score_delta > 0 && (
            <span className={`text-xs font-mono font-bold px-1.5 py-0.5 rounded ${
              isWinner
                ? 'bg-emerald-500/20 text-emerald-300'
                : 'bg-white/10 text-slate-300'
            }`}>
              +{candidate.score_delta}
            </span>
          )}
        </div>
      </div>

      {/* Product Image & Specs */}
      <div className="flex gap-3.5 mb-3">
        <div className="w-20 h-24 rounded-lg bg-black/40 overflow-hidden border border-white/[0.08] flex-shrink-0 relative group">
          <img
            src={candidate.product.image_url}
            alt={candidate.product.name}
            className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
            onError={(e) => {
              // Fallback styling if local image load needs styling
              (e.target as HTMLElement).style.opacity = '0.7';
            }}
          />
        </div>

        <div className="flex-1 min-w-0">
          <p className="text-[10px] font-mono uppercase tracking-wider text-champagne mb-0.5">
            {candidate.product.brand}
          </p>
          <h5 className="font-sans font-bold text-white text-xs leading-snug line-clamp-2 mb-1.5">
            {candidate.product.name}
          </h5>
          
          <div className="flex items-center gap-2 text-[11px] font-mono text-slate-400">
            <span>Prof: <strong className="text-white">{candidate.professional_score}</strong></span>
            <span>•</span>
            <span>Appr: <strong className="text-white">{candidate.approachable_score}</strong></span>
          </div>
        </div>
      </div>

      {/* Key Change Hypothesis */}
      <div className="bg-black/30 p-2.5 rounded-xl border border-white/[0.05] mb-2 text-xs">
        <div className="flex items-start gap-1.5">
          <Sparkles className={`w-3.5 h-3.5 mt-0.5 flex-shrink-0 ${isWinner ? 'text-emerald-400' : 'text-champagne'}`} />
          <div>
            <span className="text-[10px] font-mono uppercase text-slate-400 font-semibold block">Key Parametric Change:</span>
            <p className="text-slate-200 text-[11px] leading-relaxed mt-0.5">{candidate.key_change}</p>
          </div>
        </div>
      </div>

      {/* Rationale */}
      <p className="text-[11px] text-slate-400 leading-snug line-clamp-2">
        {candidate.rationale}
      </p>

      {/* Select button */}
      <div className="mt-3 pt-2.5 border-t border-white/[0.06] flex items-center justify-between">
        <span className="text-[10px] font-mono text-slate-400 uppercase">
          {isWinner ? 'Recommended Selection' : 'Test Variant'}
        </span>
        <div className={`text-xs font-semibold flex items-center gap-1 ${
          isWinner ? 'text-emerald-400' : 'text-slate-300'
        }`}>
          <span>{isSelected ? 'Previewing' : 'Inspect Look'}</span>
          <ArrowUpRight className="w-3.5 h-3.5" />
        </div>
      </div>
    </div>
  );
};
