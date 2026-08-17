import React from 'react';
import { CheckCircle2, CircleDot, Clock, Cpu, Sparkles, Zap } from 'lucide-react';

export interface TimelineStep {
  id: string;
  title: string;
  agent: string;
  description: string;
  status: 'pending' | 'active' | 'completed';
}

interface AgentTimelineProps {
  steps: TimelineStep[];
  currentStepIndex: number;
  isCompact?: boolean;
}

export const AgentTimeline: React.FC<AgentTimelineProps> = ({
  steps,
  currentStepIndex,
  isCompact = false
}) => {
  if (isCompact) {
    return (
      <div className="w-full bg-[#12141A] rounded-xl p-3.5 border border-white/[0.08]">
        <div className="flex items-center justify-between mb-2">
          <div className="flex items-center gap-2">
            <span className="w-2 h-2 rounded-full bg-champagne animate-pulse"></span>
            <span className="text-[11px] font-mono uppercase tracking-wider text-slate-300">
              Agent Orchestration Pipeline
            </span>
          </div>
          <span className="text-[11px] font-mono text-champagne">
            Stage {Math.min(currentStepIndex + 1, steps.length)} of {steps.length}
          </span>
        </div>

        {/* Mini progress bar */}
        <div className="w-full bg-black/40 h-1.5 rounded-full overflow-hidden mb-3">
          <div
            className="h-full bg-gradient-to-r from-champagne to-emerald-400 transition-all duration-500"
            style={{ width: `${((currentStepIndex + 1) / steps.length) * 100}%` }}
          />
        </div>

        {/* Current Active Step Callout */}
        {steps[currentStepIndex] && (
          <div className="flex items-center gap-2.5 text-xs text-slate-200 bg-white/[0.03] p-2 rounded-lg border border-white/[0.05]">
            <span className="text-champagne font-mono text-[10px] uppercase font-bold px-1.5 py-0.5 rounded bg-champagne/10 border border-champagne/20">
              {steps[currentStepIndex].agent}
            </span>
            <span className="font-semibold text-white">{steps[currentStepIndex].title}:</span>
            <span className="text-slate-400 truncate">{steps[currentStepIndex].description}</span>
          </div>
        )}
      </div>
    );
  }

  return (
    <div className="w-full bg-[#12141A]/95 backdrop-blur-xl rounded-2xl p-6 border border-white/[0.1] shadow-2xl">
      <div className="flex items-center justify-between mb-6 pb-4 border-b border-white/[0.06]">
        <div className="flex items-center gap-3">
          <div className="p-2 rounded-xl bg-champagne/10 text-champagne border border-champagne/20">
            <Cpu className="w-5 h-5 animate-pulse" />
          </div>
          <div>
            <h3 className="font-sans font-bold text-white text-base">Agentic Simulation Pipeline</h3>
            <p className="text-xs text-slate-400">Deterministic counterfactual search & YouCam VTO evaluation</p>
          </div>
        </div>
        <div className="text-right">
          <span className="text-xs font-mono px-3 py-1 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
            Active Reasoning
          </span>
        </div>
      </div>

      <div className="space-y-4">
        {steps.map((step, idx) => {
          const isDone = step.status === 'completed' || idx < currentStepIndex;
          const isActive = step.status === 'active' || idx === currentStepIndex;
          const isPending = step.status === 'pending' && idx > currentStepIndex;

          return (
            <div
              key={step.id}
              className={`flex items-start gap-4 p-3 rounded-xl transition-all duration-300 ${
                isActive
                  ? 'bg-champagne/10 border border-champagne/30 shadow-lg shadow-champagne/5'
                  : isDone
                  ? 'bg-white/[0.02] border border-white/[0.05]'
                  : 'opacity-40'
              }`}
            >
              <div className="mt-0.5">
                {isDone ? (
                  <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                ) : isActive ? (
                  <div className="relative">
                    <CircleDot className="w-5 h-5 text-champagne animate-pulse" />
                    <span className="absolute -inset-1 rounded-full bg-champagne/30 animate-ping" />
                  </div>
                ) : (
                  <Clock className="w-5 h-5 text-slate-600" />
                )}
              </div>

              <div className="flex-1">
                <div className="flex items-center justify-between gap-2 mb-1">
                  <div className="flex items-center gap-2">
                    <span className="text-xs font-bold text-white tracking-wide">{step.title}</span>
                    <span className="text-[10px] font-mono uppercase px-2 py-0.5 rounded bg-white/[0.06] text-slate-300">
                      {step.agent}
                    </span>
                  </div>
                  {isActive && (
                    <span className="text-[10px] font-mono text-champagne animate-pulse font-semibold">
                      PROCESSING...
                    </span>
                  )}
                </div>
                <p className="text-xs text-slate-400">{step.description}</p>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};
