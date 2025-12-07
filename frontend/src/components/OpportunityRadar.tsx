"use client";

import { useState } from "react";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/Card";
import { Select } from "@/components/ui/Select";
import { ScoreBadge } from "@/components/ui/ScoreBadge";
import { cn, formatCurrency, getScoreColor, getTrendLabel, getTrendColor } from "@/lib/utils";

// Sample data for demo
const REGIONS = [
  { value: "1", label: "Bratislavský kraj" },
  { value: "2", label: "Trnavský kraj" },
  { value: "3", label: "Trenčiansky kraj" },
  { value: "4", label: "Nitriansky kraj" },
  { value: "5", label: "Žilinský kraj" },
  { value: "6", label: "Banskobystrický kraj" },
  { value: "7", label: "Prešovský kraj" },
  { value: "8", label: "Košický kraj" },
];

const SAMPLE_OPPORTUNITIES = [
  {
    id: 1,
    name: "IT služby",
    score: 78.5,
    demand: 85,
    competition: 35,
    profitability: 80,
    trend: "strong_growth",
    monthlyRevenue: 2500,
    monthlyProfit: 1800,
    priceRange: "€35-50/hod",
  },
  {
    id: 2,
    name: "Vzdelávanie a koučing",
    score: 75.2,
    demand: 80,
    competition: 40,
    profitability: 75,
    trend: "strong_growth",
    monthlyRevenue: 1800,
    monthlyProfit: 1400,
    priceRange: "€20-60/hod",
  },
  {
    id: 3,
    name: "Kreatívne služby",
    score: 72.8,
    demand: 75,
    competition: 30,
    profitability: 70,
    trend: "growth",
    monthlyRevenue: 1500,
    monthlyProfit: 1100,
    priceRange: "€25-40/hod",
  },
  {
    id: 4,
    name: "Fitness a wellness",
    score: 68.5,
    demand: 70,
    competition: 45,
    profitability: 65,
    trend: "growth",
    monthlyRevenue: 1200,
    monthlyProfit: 850,
    priceRange: "€20-30/hod",
  },
  {
    id: 5,
    name: "Grafický dizajn",
    score: 65.3,
    demand: 65,
    competition: 50,
    profitability: 65,
    trend: "growth",
    monthlyRevenue: 1100,
    monthlyProfit: 750,
    priceRange: "€20-35/hod",
  },
];

export function OpportunityRadar() {
  const [selectedRegion, setSelectedRegion] = useState("1");
  const [selectedOpportunity, setSelectedOpportunity] = useState<number | null>(null);

  return (
    <div className="space-y-6">
      {/* Header with filters */}
      <div className="flex flex-col sm:flex-row gap-4 items-start sm:items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">Opportunity Radar</h2>
          <p className="text-gray-600">Nájdite najlepšie príležitosti vo vašom regióne</p>
        </div>
        <div className="w-full sm:w-64">
          <Select
            options={REGIONS}
            value={selectedRegion}
            onChange={(e) => setSelectedRegion(e.target.value)}
            label="Vyberte región"
          />
        </div>
      </div>

      {/* Map placeholder */}
      <Card>
        <CardContent className="p-0">
          <div className="relative h-[400px] bg-gradient-to-br from-primary-100 to-primary-200 rounded-xl overflow-hidden">
            {/* SVG Map of Slovakia */}
            <svg
              viewBox="0 0 800 400"
              className="w-full h-full"
              style={{ maxHeight: "400px" }}
            >
              {/* Simplified Slovakia regions */}
              <g className="regions">
                {/* Bratislavský kraj */}
                <path
                  d="M80,200 L120,180 L140,200 L130,230 L100,240 L80,220 Z"
                  className={cn(
                    "transition-colors duration-200 cursor-pointer",
                    selectedRegion === "1"
                      ? "fill-primary-500 stroke-primary-700"
                      : "fill-primary-300 stroke-primary-500 hover:fill-primary-400"
                  )}
                  strokeWidth="2"
                  onClick={() => setSelectedRegion("1")}
                />
                {/* Trnavský kraj */}
                <path
                  d="M120,180 L180,160 L200,190 L180,230 L140,200 Z"
                  className={cn(
                    "transition-colors duration-200 cursor-pointer",
                    selectedRegion === "2"
                      ? "fill-primary-500 stroke-primary-700"
                      : "fill-primary-300 stroke-primary-500 hover:fill-primary-400"
                  )}
                  strokeWidth="2"
                  onClick={() => setSelectedRegion("2")}
                />
                {/* Trenčiansky kraj */}
                <path
                  d="M180,160 L240,120 L280,150 L260,200 L200,190 Z"
                  className={cn(
                    "transition-colors duration-200 cursor-pointer",
                    selectedRegion === "3"
                      ? "fill-primary-500 stroke-primary-700"
                      : "fill-primary-300 stroke-primary-500 hover:fill-primary-400"
                  )}
                  strokeWidth="2"
                  onClick={() => setSelectedRegion("3")}
                />
                {/* Nitriansky kraj */}
                <path
                  d="M180,230 L200,190 L260,200 L280,250 L240,280 L180,260 Z"
                  className={cn(
                    "transition-colors duration-200 cursor-pointer",
                    selectedRegion === "4"
                      ? "fill-primary-500 stroke-primary-700"
                      : "fill-primary-300 stroke-primary-500 hover:fill-primary-400"
                  )}
                  strokeWidth="2"
                  onClick={() => setSelectedRegion("4")}
                />
                {/* Žilinský kraj */}
                <path
                  d="M280,150 L360,100 L420,130 L400,180 L340,200 L260,200 Z"
                  className={cn(
                    "transition-colors duration-200 cursor-pointer",
                    selectedRegion === "5"
                      ? "fill-primary-500 stroke-primary-700"
                      : "fill-primary-300 stroke-primary-500 hover:fill-primary-400"
                  )}
                  strokeWidth="2"
                  onClick={() => setSelectedRegion("5")}
                />
                {/* Banskobystrický kraj */}
                <path
                  d="M280,250 L340,200 L400,180 L460,220 L440,280 L380,300 L280,280 Z"
                  className={cn(
                    "transition-colors duration-200 cursor-pointer",
                    selectedRegion === "6"
                      ? "fill-primary-500 stroke-primary-700"
                      : "fill-primary-300 stroke-primary-500 hover:fill-primary-400"
                  )}
                  strokeWidth="2"
                  onClick={() => setSelectedRegion("6")}
                />
                {/* Prešovský kraj */}
                <path
                  d="M420,130 L520,80 L600,110 L580,180 L500,200 L460,220 L400,180 Z"
                  className={cn(
                    "transition-colors duration-200 cursor-pointer",
                    selectedRegion === "7"
                      ? "fill-primary-500 stroke-primary-700"
                      : "fill-primary-300 stroke-primary-500 hover:fill-primary-400"
                  )}
                  strokeWidth="2"
                  onClick={() => setSelectedRegion("7")}
                />
                {/* Košický kraj */}
                <path
                  d="M460,220 L500,200 L580,180 L620,220 L600,280 L520,300 L440,280 Z"
                  className={cn(
                    "transition-colors duration-200 cursor-pointer",
                    selectedRegion === "8"
                      ? "fill-primary-500 stroke-primary-700"
                      : "fill-primary-300 stroke-primary-500 hover:fill-primary-400"
                  )}
                  strokeWidth="2"
                  onClick={() => setSelectedRegion("8")}
                />
              </g>

              {/* Region labels */}
              <g className="labels text-xs fill-white font-medium">
                <text x="105" y="215">BA</text>
                <text x="160" y="200">TT</text>
                <text x="225" y="165">TN</text>
                <text x="220" y="245">NR</text>
                <text x="340" y="160">ZA</text>
                <text x="360" y="250">BB</text>
                <text x="500" y="155">PO</text>
                <text x="530" y="245">KE</text>
              </g>

              {/* Score indicators */}
              <g className="scores">
                <circle cx="105" cy="200" r="15" className="fill-green-500" />
                <text x="105" y="205" className="text-xs fill-white font-bold text-center" textAnchor="middle">78</text>
              </g>
            </svg>

            {/* Legend */}
            <div className="absolute bottom-4 right-4 bg-white/90 backdrop-blur-sm rounded-lg p-3 shadow-lg">
              <p className="text-xs font-medium text-gray-700 mb-2">Opportunity Score</p>
              <div className="flex items-center gap-2 text-xs">
                <div className="flex items-center gap-1">
                  <div className="w-3 h-3 rounded-full bg-green-500" />
                  <span>80+</span>
                </div>
                <div className="flex items-center gap-1">
                  <div className="w-3 h-3 rounded-full bg-blue-500" />
                  <span>65+</span>
                </div>
                <div className="flex items-center gap-1">
                  <div className="w-3 h-3 rounded-full bg-yellow-500" />
                  <span>50+</span>
                </div>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Opportunities list */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {SAMPLE_OPPORTUNITIES.map((opp) => (
          <Card
            key={opp.id}
            variant="hover"
            className={cn(
              "cursor-pointer",
              selectedOpportunity === opp.id && "ring-2 ring-primary-500"
            )}
            onClick={() => setSelectedOpportunity(opp.id)}
          >
            <CardContent className="p-4">
              <div className="flex items-start justify-between mb-3">
                <div>
                  <h3 className="font-semibold text-gray-900">{opp.name}</h3>
                  <p className={cn("text-sm", getTrendColor(opp.trend))}>
                    {getTrendLabel(opp.trend)}
                  </p>
                </div>
                <ScoreBadge score={opp.score} size="sm" />
              </div>

              <div className="space-y-2 text-sm">
                <div className="flex justify-between">
                  <span className="text-gray-500">Dopyt</span>
                  <div className="flex items-center gap-2">
                    <div className="w-24 h-2 bg-gray-200 rounded-full overflow-hidden">
                      <div
                        className="h-full bg-primary-500 rounded-full"
                        style={{ width: `${opp.demand}%` }}
                      />
                    </div>
                    <span className="text-gray-700">{opp.demand}</span>
                  </div>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-500">Konkurencia</span>
                  <div className="flex items-center gap-2">
                    <div className="w-24 h-2 bg-gray-200 rounded-full overflow-hidden">
                      <div
                        className="h-full bg-orange-500 rounded-full"
                        style={{ width: `${opp.competition}%` }}
                      />
                    </div>
                    <span className="text-gray-700">{opp.competition}</span>
                  </div>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-500">Ziskovosť</span>
                  <div className="flex items-center gap-2">
                    <div className="w-24 h-2 bg-gray-200 rounded-full overflow-hidden">
                      <div
                        className="h-full bg-green-500 rounded-full"
                        style={{ width: `${opp.profitability}%` }}
                      />
                    </div>
                    <span className="text-gray-700">{opp.profitability}</span>
                  </div>
                </div>
              </div>

              <div className="mt-4 pt-3 border-t border-gray-100 flex justify-between text-sm">
                <div>
                  <p className="text-gray-500">Odhadovaný zisk</p>
                  <p className="font-semibold text-green-600">
                    {formatCurrency(opp.monthlyProfit)}/mes
                  </p>
                </div>
                <div className="text-right">
                  <p className="text-gray-500">Cenové rozpätie</p>
                  <p className="font-medium text-gray-900">{opp.priceRange}</p>
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
