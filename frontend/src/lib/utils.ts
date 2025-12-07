import { type ClassValue, clsx } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export function formatCurrency(amount: number, currency = "EUR"): string {
  return new Intl.NumberFormat("sk-SK", {
    style: "currency",
    currency,
    minimumFractionDigits: 0,
    maximumFractionDigits: 0,
  }).format(amount);
}

export function formatNumber(num: number): string {
  return new Intl.NumberFormat("sk-SK").format(num);
}

export function formatPercent(value: number, decimals = 1): string {
  return `${value.toFixed(decimals)}%`;
}

export function getScoreColor(score: number): string {
  if (score >= 80) return "text-green-600";
  if (score >= 65) return "text-blue-600";
  if (score >= 50) return "text-yellow-600";
  if (score >= 35) return "text-orange-600";
  return "text-red-600";
}

export function getScoreBgColor(score: number): string {
  if (score >= 80) return "bg-green-500";
  if (score >= 65) return "bg-blue-500";
  if (score >= 50) return "bg-yellow-500";
  if (score >= 35) return "bg-orange-500";
  return "bg-red-500";
}

export function getScoreLabel(score: number): string {
  if (score >= 80) return "Výborná";
  if (score >= 65) return "Dobrá";
  if (score >= 50) return "Priemerná";
  if (score >= 35) return "Slabšia";
  return "Náročná";
}

export function getTrendIcon(trend: string): string {
  switch (trend) {
    case "strong_growth":
      return "trending-up";
    case "growth":
      return "arrow-up";
    case "stable":
      return "minus";
    case "declining":
      return "arrow-down";
    case "volatile":
      return "activity";
    default:
      return "minus";
  }
}

export function getTrendColor(trend: string): string {
  switch (trend) {
    case "strong_growth":
      return "text-green-600";
    case "growth":
      return "text-green-500";
    case "stable":
      return "text-gray-500";
    case "declining":
      return "text-red-500";
    case "volatile":
      return "text-yellow-500";
    default:
      return "text-gray-500";
  }
}

export function getTrendLabel(trend: string): string {
  switch (trend) {
    case "strong_growth":
      return "Silný rast";
    case "growth":
      return "Rastie";
    case "stable":
      return "Stabilný";
    case "declining":
      return "Klesá";
    case "volatile":
      return "Volatilný";
    default:
      return "Neznámy";
  }
}
