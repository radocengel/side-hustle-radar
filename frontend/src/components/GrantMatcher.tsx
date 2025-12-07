"use client";

import { useState } from "react";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/Card";
import { Select } from "@/components/ui/Select";
import { Button } from "@/components/ui/Button";
import { cn, formatCurrency } from "@/lib/utils";

interface Grant {
  id: number;
  name: string;
  provider: string;
  type: string;
  minAmount: number;
  maxAmount: number;
  matchScore: number;
  eligible: boolean;
  requirements: string[];
  missingRequirements: string[];
}

const SAMPLE_GRANTS: Grant[] = [
  {
    id: 1,
    name: "Príspevok na samostatnú zárobkovú činnosť",
    provider: "ÚPSVaR",
    type: "upsvr",
    minAmount: 5500,
    maxAmount: 7592,
    matchScore: 95,
    eligible: true,
    requirements: [
      "Evidencia na úrade práce min. 3 mesiace",
      "Podnikateľský plán",
      "Záväzok prevádzkovania 3 roky",
    ],
    missingRequirements: [],
  },
  {
    id: 2,
    name: "SBA Mikropôžička",
    provider: "Slovak Business Agency",
    type: "sba",
    minAmount: 2500,
    maxAmount: 50000,
    matchScore: 80,
    eligible: true,
    requirements: [
      "Podnikateľský plán",
      "Doklad o založení živnosti",
    ],
    missingRequirements: [],
  },
  {
    id: 3,
    name: "Program Slovensko - Podpora MSP",
    provider: "MIRRI SR",
    type: "eu_funds",
    minAmount: 10000,
    maxAmount: 200000,
    matchScore: 60,
    eligible: false,
    requirements: [
      "Sídlo mimo Bratislavy",
      "Podnikateľský plán",
      "Podnikanie max. 3 roky",
    ],
    missingRequirements: ["Sídlo mimo Bratislavy"],
  },
  {
    id: 4,
    name: "Plán obnovy - Digitalizácia",
    provider: "Ministerstvo investícií",
    type: "recovery_plan",
    minAmount: 5000,
    maxAmount: 100000,
    matchScore: 45,
    eligible: false,
    requirements: [
      "IT/Digitálne služby",
      "Podnikateľský plán",
    ],
    missingRequirements: ["IT/Digitálne služby"],
  },
];

const REGIONS = [
  { value: "", label: "Vyberte región" },
  { value: "BA", label: "Bratislavský kraj" },
  { value: "TT", label: "Trnavský kraj" },
  { value: "TN", label: "Trenčiansky kraj" },
  { value: "NR", label: "Nitriansky kraj" },
  { value: "ZA", label: "Žilinský kraj" },
  { value: "BB", label: "Banskobystrický kraj" },
  { value: "PO", label: "Prešovský kraj" },
  { value: "KE", label: "Košický kraj" },
];

export function GrantMatcher() {
  const [region, setRegion] = useState("");
  const [isUnemployed, setIsUnemployed] = useState(false);
  const [unemploymentMonths, setUnemploymentMonths] = useState(0);
  const [showOnlyEligible, setShowOnlyEligible] = useState(false);

  const filteredGrants = SAMPLE_GRANTS.filter(
    (grant) => !showOnlyEligible || grant.eligible
  );

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-gray-900">Grant Matcher</h2>
        <p className="text-gray-600">
          Nájdite dostupné granty a dotácie pre váš side hustle
        </p>
      </div>

      {/* Filters */}
      <Card>
        <CardHeader>
          <CardTitle>Váš profil</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <Select
              label="Región"
              options={REGIONS}
              value={region}
              onChange={(e) => setRegion(e.target.value)}
            />

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1.5">
                Ste evidovaný na úrade práce?
              </label>
              <div className="flex gap-4">
                <label className="flex items-center">
                  <input
                    type="radio"
                    className="mr-2"
                    checked={isUnemployed}
                    onChange={() => setIsUnemployed(true)}
                  />
                  Áno
                </label>
                <label className="flex items-center">
                  <input
                    type="radio"
                    className="mr-2"
                    checked={!isUnemployed}
                    onChange={() => setIsUnemployed(false)}
                  />
                  Nie
                </label>
              </div>
            </div>

            {isUnemployed && (
              <Select
                label="Počet mesiacov"
                options={[
                  { value: "0", label: "Menej ako 3" },
                  { value: "3", label: "3-6 mesiacov" },
                  { value: "6", label: "6-12 mesiacov" },
                  { value: "12", label: "Viac ako 12" },
                ]}
                value={String(unemploymentMonths)}
                onChange={(e) => setUnemploymentMonths(Number(e.target.value))}
              />
            )}
          </div>

          <div className="mt-4 flex items-center gap-4">
            <label className="flex items-center cursor-pointer">
              <input
                type="checkbox"
                className="mr-2 rounded"
                checked={showOnlyEligible}
                onChange={(e) => setShowOnlyEligible(e.target.checked)}
              />
              <span className="text-sm text-gray-700">
                Zobraziť len granty, na ktoré spĺňam podmienky
              </span>
            </label>
          </div>
        </CardContent>
      </Card>

      {/* Grants list */}
      <div className="space-y-4">
        {filteredGrants.map((grant) => (
          <Card
            key={grant.id}
            variant="hover"
            className={cn(!grant.eligible && "opacity-75")}
          >
            <CardContent className="p-6">
              <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
                <div className="flex-1">
                  <div className="flex items-start gap-3">
                    <div
                      className={cn(
                        "w-12 h-12 rounded-lg flex items-center justify-center text-white font-bold",
                        grant.eligible ? "bg-green-500" : "bg-gray-400"
                      )}
                    >
                      {grant.matchScore}%
                    </div>
                    <div>
                      <h3 className="font-semibold text-gray-900">{grant.name}</h3>
                      <p className="text-sm text-gray-500">{grant.provider}</p>
                    </div>
                  </div>

                  <div className="mt-4 flex flex-wrap gap-2">
                    {grant.requirements.map((req, idx) => (
                      <span
                        key={idx}
                        className={cn(
                          "px-2 py-1 rounded-full text-xs",
                          grant.missingRequirements.includes(req)
                            ? "bg-red-100 text-red-700"
                            : "bg-green-100 text-green-700"
                        )}
                      >
                        {grant.missingRequirements.includes(req) ? "✗" : "✓"} {req}
                      </span>
                    ))}
                  </div>
                </div>

                <div className="flex flex-col items-end gap-2">
                  <div className="text-right">
                    <p className="text-sm text-gray-500">Výška príspevku</p>
                    <p className="text-xl font-bold text-primary-600">
                      {formatCurrency(grant.minAmount)} - {formatCurrency(grant.maxAmount)}
                    </p>
                  </div>
                  <Button
                    variant={grant.eligible ? "primary" : "secondary"}
                    size="sm"
                  >
                    {grant.eligible ? "Zistiť viac" : "Nesplnené podmienky"}
                  </Button>
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>

      {/* Summary */}
      <Card variant="bordered" className="bg-primary-50">
        <CardContent className="p-6">
          <div className="flex flex-col md:flex-row items-center justify-between gap-4">
            <div>
              <h3 className="font-semibold text-gray-900">
                Celkovo dostupných grantov: {filteredGrants.length}
              </h3>
              <p className="text-gray-600">
                Spĺňate podmienky pre{" "}
                <span className="font-bold text-green-600">
                  {filteredGrants.filter((g) => g.eligible).length}
                </span>{" "}
                grantov v celkovej hodnote až{" "}
                <span className="font-bold text-primary-600">
                  {formatCurrency(
                    filteredGrants
                      .filter((g) => g.eligible)
                      .reduce((sum, g) => sum + g.maxAmount, 0)
                  )}
                </span>
              </p>
            </div>
            <Button variant="primary">Stiahnuť prehľad (PDF)</Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
