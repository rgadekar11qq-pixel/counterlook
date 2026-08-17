import React, { useEffect, useState } from 'react';

interface ScoreDialProps {
  score: number;
  label?: string;
  sublabel?: string;
  size?: 'sm' | 'md' | 'lg';
  showDelta?: boolean;
  delta?: number;
}

export const ScoreDial: React.FC<ScoreDialProps> = ({
  score,
  label = "VISUAL DECISION SCORE",
  sublabel = "AI-derived visual alignment based on goal, occasion, product attributes, and simulated appearance.",
  size = 'md',
  showDelta = false,
  delta = 0
}) => {
  const [displayScore, setDisplayScore] = useState(0);

  useEffect(() => {
    let start = 0;
    const duration = 1000; // ms
    const startTime = performance.now();

    const animate = (currentTime: number) => {
      const elapsed = currentTime - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const ease = 1 - Math.pow(1 - progress, 3);
      const currentVal = Math.round(start + (score - start) * ease);
      setDisplayScore(currentVal);

      if (progress < 1) {
        requestAnimationFrame(animate);
      }
    };

    requestAnimationFrame(animate);
  }, [score]);

  // Color logic
  const isHigh = score >= 85;
  const isMedium = score >= 70 && score < 85;
  const strokeColor = isHigh ? '#10B981' : isMedium ? '#F59E0B' : '#E11D48';
  const glowColor = isHigh ? 'rgba(16, 185, 129, 0.3)' : 'rgba(225, 29, 72, 0.2)';

  const radius = size === 'lg' ? 60 : size === 'md' ? 46 : 34;
  const strokeWidth = size === 'lg' ? 7 : size === 'md' ? 5 : 4;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = circumference - (displayScore / 100) * circumference;

  return (
    <div className="flex items-center gap-5">
      <div className="relative flex items-center justify-center flex-shrink-0">
        <svg
          className="transform -rotate-90 transition-all duration-300"
          width={(radius + strokeWidth) * 2}
          height={(radius + strokeWidth) * 2}
        >
          {/* Background track */}
          <circle
            cx={radius + strokeWidth}
            cy={radius + strokeWidth}
            r={radius}
            stroke="#1F2430"
            strokeWidth={strokeWidth}
            fill="transparent"
          />
          {/* Animated score arc */}
          <circle
            cx={radius + strokeWidth}
            cy={radius + strokeWidth}
            r={radius}
            stroke={strokeColor}
            strokeWidth={strokeWidth}
            strokeDasharray={circumference}
            strokeDashoffset={strokeDashoffset}
            strokeLinecap="round"
            fill="transparent"
            style={{
              transition: 'stroke-dashoffset 0.1s ease-out',
              filter: `drop-shadow(0 0 8px ${glowColor})`
            }}
          />
        </svg>

        {/* Center score readout */}
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <span className={`font-mono font-extrabold tracking-tight text-white leading-none ${
            size === 'lg' ? 'text-4xl' : size === 'md' ? 'text-3xl' : 'text-xl'
          }`}>
            {displayScore}
          </span>
          <span className="text-[10px] font-mono text-slate-400 uppercase tracking-widest mt-0.5">
            / 100
          </span>
        </div>
      </div>

      <div>
        <div className="flex items-center gap-2 mb-1">
          <h4 className="font-sans font-bold text-white text-sm sm:text-base leading-snug tracking-wide">{label}</h4>
          {showDelta && delta > 0 && (
            <span className="px-2 py-0.5 rounded-full text-xs font-mono font-bold bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
              +{delta} GAIN
            </span>
          )}
        </div>
        <p className="text-xs text-slate-400 leading-relaxed max-w-xs">{sublabel}</p>
      </div>
    </div>
  );
};
