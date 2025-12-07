"use client";

import { useState, useEffect } from "react";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/Card";
import { Input } from "@/components/ui/Input";
import { Select } from "@/components/ui/Select";
import { Button } from "@/components/ui/Button";
import { formatCurrency, cn } from "@/lib/utils";

interface TaxBreakdown {
  incomeTax: number;
  healthInsurance: number;
  socialInsurance: number;
  total: number;
}

interface CalculationResult {
  monthlyRevenue: number;
  monthlyExpenses: number;
  monthlyProfitGross: number;
  monthlyProfitNet: number;
  effectiveTaxRate: number;
  hourlyRate: number;
  breakdown: TaxBreakdown;
  recommendations: string[];
}

// Slovak tax constants 2025
const TAX_CONSTANTS = {
  NEZDANITELNA_CAST: 5646.24,
  TAX_RATE_15: 0.15,
  HEALTH_RATE: 0.15,
  HEALTH_MIN_MONTHLY: 97.8,
  SOCIAL_RATE: 0.3315,
  SOCIAL_MIN_MONTHLY: 216.13,
  SOCIAL_THRESHOLD: 7824,
  PAUSAL_RATE: 0.6,
  PAUSAL_MAX: 20000,
};

function calculateProfit(
  monthlyRevenue: number,
  monthlyExpenses: number,
  expenseType: "pausal" | "skutocne"
): CalculationResult {
  const annualRevenue = monthlyRevenue * 12;
  const annualExpensesActual = monthlyExpenses * 12;

  // Calculate deductible expenses
  let deductibleExpenses: number;
  if (expenseType === "pausal") {
    deductibleExpenses = Math.min(
      annualRevenue * TAX_CONSTANTS.PAUSAL_RATE,
      TAX_CONSTANTS.PAUSAL_MAX
    );
  } else {
    deductibleExpenses = annualExpensesActual;
  }

  // Tax base
  const taxBase = annualRevenue - deductibleExpenses;
  const adjustedTaxBase = Math.max(0, taxBase - TAX_CONSTANTS.NEZDANITELNA_CAST);

  // Income tax
  const incomeTax = adjustedTaxBase * TAX_CONSTANTS.TAX_RATE_15;

  // Health insurance
  const healthBase = Math.max(taxBase / 2, TAX_CONSTANTS.HEALTH_MIN_MONTHLY * 12 / TAX_CONSTANTS.HEALTH_RATE);
  const healthInsurance = Math.max(
    healthBase * TAX_CONSTANTS.HEALTH_RATE,
    TAX_CONSTANTS.HEALTH_MIN_MONTHLY * 12
  );

  // Social insurance (only if revenue > threshold)
  let socialInsurance = 0;
  if (annualRevenue > TAX_CONSTANTS.SOCIAL_THRESHOLD) {
    const socialBase = taxBase / 2;
    socialInsurance = Math.max(
      socialBase * TAX_CONSTANTS.SOCIAL_RATE,
      TAX_CONSTANTS.SOCIAL_MIN_MONTHLY * 12
    );
  }

  const totalTaxBurden = incomeTax + healthInsurance + socialInsurance;
  const netProfit = annualRevenue - annualExpensesActual - totalTaxBurden;
  const effectiveTaxRate = annualRevenue > 0 ? (totalTaxBurden / annualRevenue) * 100 : 0;

  // Recommendations
  const recommendations: string[] = [];
  if (expenseType === "pausal" && monthlyExpenses / monthlyRevenue > 0.6) {
    recommendations.push(
      "Vaše skutočné výdavky presahujú paušál 60%. Zvážte vedenie účtovníctva."
    );
  }
  if (annualRevenue > 45000) {
    recommendations.push(
      "Blížite sa k hranici pre povinnú registráciu DPH (€49,790/rok)."
    );
  }
  if (netProfit < TAX_CONSTANTS.HEALTH_MIN_MONTHLY * 12 + TAX_CONSTANTS.SOCIAL_MIN_MONTHLY * 12) {
    recommendations.push(
      "Váš zisk nepokrýva minimálne odvody. Zvýšte obrat alebo znížte náklady."
    );
  }

  return {
    monthlyRevenue,
    monthlyExpenses,
    monthlyProfitGross: taxBase / 12,
    monthlyProfitNet: netProfit / 12,
    effectiveTaxRate,
    hourlyRate: netProfit / 12 / 160,
    breakdown: {
      incomeTax: incomeTax / 12,
      healthInsurance: healthInsurance / 12,
      socialInsurance: socialInsurance / 12,
      total: totalTaxBurden / 12,
    },
    recommendations,
  };
}

export function ProfitCalculator() {
  const [monthlyRevenue, setMonthlyRevenue] = useState<number>(2000);
  const [monthlyExpenses, setMonthlyExpenses] = useState<number>(500);
  const [expenseType, setExpenseType] = useState<"pausal" | "skutocne">("pausal");
  const [result, setResult] = useState<CalculationResult | null>(null);

  useEffect(() => {
    if (monthlyRevenue > 0) {
      const calc = calculateProfit(monthlyRevenue, monthlyExpenses, expenseType);
      setResult(calc);
    }
  }, [monthlyRevenue, monthlyExpenses, expenseType]);

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-gray-900">Profit Kalkulačka</h2>
        <p className="text-gray-600">
          Vypočítajte si čistý zisk zo živnosti vrátane daní a odvodov
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Input Section */}
        <Card>
          <CardHeader>
            <CardTitle>Vstupné údaje</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <Input
              label="Mesačný obrat (€)"
              type="number"
              value={monthlyRevenue}
              onChange={(e) => setMonthlyRevenue(Number(e.target.value))}
              min={0}
              hint="Predpokladaný mesačný príjem z podnikania"
            />

            <Input
              label="Mesačné náklady (€)"
              type="number"
              value={monthlyExpenses}
              onChange={(e) => setMonthlyExpenses(Number(e.target.value))}
              min={0}
              hint="Materiál, doprava, náradie, atď."
            />

            <Select
              label="Typ výdavkov"
              options={[
                { value: "pausal", label: "Paušálne výdavky (60%)" },
                { value: "skutocne", label: "Skutočné výdavky" },
              ]}
              value={expenseType}
              onChange={(e) => setExpenseType(e.target.value as "pausal" | "skutocne")}
            />

            {/* Quick presets */}
            <div>
              <p className="text-sm text-gray-500 mb-2">Rýchle nastavenia:</p>
              <div className="flex flex-wrap gap-2">
                {[
                  { revenue: 1000, expenses: 200, label: "€1,000/mes" },
                  { revenue: 2000, expenses: 400, label: "€2,000/mes" },
                  { revenue: 3000, expenses: 600, label: "€3,000/mes" },
                  { revenue: 5000, expenses: 1000, label: "€5,000/mes" },
                ].map((preset) => (
                  <Button
                    key={preset.label}
                    variant="secondary"
                    size="sm"
                    onClick={() => {
                      setMonthlyRevenue(preset.revenue);
                      setMonthlyExpenses(preset.expenses);
                    }}
                  >
                    {preset.label}
                  </Button>
                ))}
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Results Section */}
        {result && (
          <Card>
            <CardHeader>
              <CardTitle>Výsledky</CardTitle>
            </CardHeader>
            <CardContent className="space-y-6">
              {/* Main result */}
              <div className="text-center p-6 bg-gradient-to-br from-primary-50 to-primary-100 rounded-xl">
                <p className="text-sm text-gray-600 mb-1">Čistý mesačný zisk</p>
                <p className="text-4xl font-bold text-primary-600">
                  {formatCurrency(result.monthlyProfitNet)}
                </p>
                <p className="text-sm text-gray-500 mt-2">
                  Hodinová sadzba: {formatCurrency(result.hourlyRate)}/hod
                </p>
              </div>

              {/* Tax breakdown */}
              <div>
                <h4 className="font-medium text-gray-900 mb-3">Mesačné odvody a dane</h4>
                <div className="space-y-2">
                  <div className="flex justify-between py-2 border-b border-gray-100">
                    <span className="text-gray-600">Daň z príjmu (15%)</span>
                    <span className="font-medium">{formatCurrency(result.breakdown.incomeTax)}</span>
                  </div>
                  <div className="flex justify-between py-2 border-b border-gray-100">
                    <span className="text-gray-600">Zdravotné poistenie</span>
                    <span className="font-medium">{formatCurrency(result.breakdown.healthInsurance)}</span>
                  </div>
                  <div className="flex justify-between py-2 border-b border-gray-100">
                    <span className="text-gray-600">Sociálne poistenie</span>
                    <span className="font-medium">
                      {result.breakdown.socialInsurance > 0
                        ? formatCurrency(result.breakdown.socialInsurance)
                        : "€0 (pod hranicou)"}
                    </span>
                  </div>
                  <div className="flex justify-between py-2 font-semibold">
                    <span>Celkové odvody</span>
                    <span className="text-red-600">{formatCurrency(result.breakdown.total)}</span>
                  </div>
                </div>
              </div>

              {/* Effective tax rate */}
              <div className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                <span className="text-gray-600">Efektívna daňová sadzba</span>
                <span className={cn(
                  "text-xl font-bold",
                  result.effectiveTaxRate > 40 ? "text-red-600" :
                  result.effectiveTaxRate > 30 ? "text-yellow-600" : "text-green-600"
                )}>
                  {result.effectiveTaxRate.toFixed(1)}%
                </span>
              </div>

              {/* Recommendations */}
              {result.recommendations.length > 0 && (
                <div className="p-4 bg-yellow-50 rounded-lg">
                  <h4 className="font-medium text-yellow-800 mb-2">Odporúčania</h4>
                  <ul className="space-y-1">
                    {result.recommendations.map((rec, idx) => (
                      <li key={idx} className="text-sm text-yellow-700 flex items-start gap-2">
                        <span className="text-yellow-500">•</span>
                        {rec}
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </CardContent>
          </Card>
        )}
      </div>

      {/* Info cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Card variant="bordered">
          <CardContent className="p-4">
            <h4 className="font-medium text-gray-900 mb-2">Minimálne odvody 2025</h4>
            <p className="text-2xl font-bold text-primary-600">€344/mes</p>
            <p className="text-sm text-gray-500">Zdravotné + Sociálne poistenie</p>
          </CardContent>
        </Card>
        <Card variant="bordered">
          <CardContent className="p-4">
            <h4 className="font-medium text-gray-900 mb-2">Nezdaniteľná časť</h4>
            <p className="text-2xl font-bold text-primary-600">€5,646/rok</p>
            <p className="text-sm text-gray-500">Ročná suma oslobodená od dane</p>
          </CardContent>
        </Card>
        <Card variant="bordered">
          <CardContent className="p-4">
            <h4 className="font-medium text-gray-900 mb-2">Paušálne výdavky</h4>
            <p className="text-2xl font-bold text-primary-600">60%</p>
            <p className="text-sm text-gray-500">Max. €20,000/rok bez dokladov</p>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
