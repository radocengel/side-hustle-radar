"use client";

import { cn } from "@/lib/utils";
import { getScoreBgColor, getScoreLabel } from "@/lib/utils";

interface ScoreBadgeProps {
  score: number;
  size?: "sm" | "md" | "lg";
  showLabel?: boolean;
}

export function ScoreBadge({ score, size = "md", showLabel = false }: ScoreBadgeProps) {
  const sizes = {
    sm: "w-10 h-10 text-sm",
    md: "w-14 h-14 text-lg",
    lg: "w-20 h-20 text-2xl",
  };

  return (
    <div className="flex flex-col items-center gap-1">
      <div
        className={cn(
          "rounded-full flex items-center justify-center font-bold text-white shadow-lg",
          getScoreBgColor(score),
          sizes[size]
        )}
      >
        {Math.round(score)}
      </div>
      {showLabel && (
        <span className={cn("text-sm font-medium", getScoreBgColor(score).replace("bg-", "text-"))}>
          {getScoreLabel(score)}
        </span>
      )}
    </div>
  );
}
