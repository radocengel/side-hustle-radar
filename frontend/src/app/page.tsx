"use client";

import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { Card, CardContent } from "@/components/ui/Card";
import { OpportunityRadar } from "@/components/OpportunityRadar";
import { ProfitCalculator } from "@/components/ProfitCalculator";
import { GrantMatcher } from "@/components/GrantMatcher";
import { StartupGuide } from "@/components/StartupGuide";
import { cn, formatNumber } from "@/lib/utils";

type Tab = "radar" | "calculator" | "grants" | "guide";

const STATS = [
  { label: "Aktívnych živností v SR", value: 377324 },
  { label: "Nových živností ročne", value: 70000 },
  { label: "Minimálne odvody/mes", value: "€344" },
  { label: "Max. príspevok ÚPSVaR", value: "€7,592" },
];

const FEATURES = [
  {
    icon: "🎯",
    title: "Opportunity Radar",
    description: "Interaktívna mapa s heat mapou príležitostí vo vašom regióne",
  },
  {
    icon: "💰",
    title: "Profit Kalkulačka",
    description: "Realistický výpočet čistého zisku po daniach a odvodoch",
  },
  {
    icon: "🎁",
    title: "Grant Matcher",
    description: "Automatický matching na dostupné granty a dotácie",
  },
  {
    icon: "📋",
    title: "Startup Guide",
    description: "Krok-po-kroku návod na založenie živnosti",
  },
];

const PRICING = [
  {
    name: "FREE",
    price: "€0",
    period: "",
    features: ["3 checks/mesiac", "Základná kalkulačka", "Top 5 hustles"],
    highlighted: false,
  },
  {
    name: "STARTER",
    price: "€9.90",
    period: "/mes",
    features: [
      "Neobmedzený radar",
      "Profit kalkulačka",
      "Grant matcher",
      "Startup checklist",
    ],
    highlighted: true,
  },
  {
    name: "PRO",
    price: "€24.90",
    period: "/mes",
    features: [
      "Všetko zo STARTER",
      "Trend analýza",
      "Historické dáta",
      "API (1000 calls)",
      "PDF export",
    ],
    highlighted: false,
  },
];

export default function Home() {
  const [activeTab, setActiveTab] = useState<Tab | null>(null);

  return (
    <div className="min-h-screen">
      {/* Header */}
      <header className="sticky top-0 z-50 bg-white/80 backdrop-blur-md border-b border-gray-100">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-2">
              <span className="text-2xl">📡</span>
              <span className="font-bold text-xl text-gray-900">
                Side Hustle Radar
              </span>
            </div>
            <nav className="hidden md:flex items-center gap-6">
              <button
                onClick={() => setActiveTab("radar")}
                className="text-gray-600 hover:text-primary-600 transition-colors"
              >
                Radar
              </button>
              <button
                onClick={() => setActiveTab("calculator")}
                className="text-gray-600 hover:text-primary-600 transition-colors"
              >
                Kalkulačka
              </button>
              <button
                onClick={() => setActiveTab("grants")}
                className="text-gray-600 hover:text-primary-600 transition-colors"
              >
                Granty
              </button>
              <button
                onClick={() => setActiveTab("guide")}
                className="text-gray-600 hover:text-primary-600 transition-colors"
              >
                Sprievodca
              </button>
            </nav>
            <div className="flex items-center gap-3">
              <Button variant="secondary" size="sm">
                Prihlásiť
              </Button>
              <Button variant="primary" size="sm">
                Začať zadarmo
              </Button>
            </div>
          </div>
        </div>
      </header>

      {activeTab ? (
        // App content when tab is selected
        <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          {/* Tab navigation */}
          <div className="flex flex-wrap gap-2 mb-8 pb-4 border-b border-gray-200">
            {[
              { id: "radar", label: "Opportunity Radar", icon: "🎯" },
              { id: "calculator", label: "Profit Kalkulačka", icon: "💰" },
              { id: "grants", label: "Grant Matcher", icon: "🎁" },
              { id: "guide", label: "Startup Guide", icon: "📋" },
            ].map((tab) => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id as Tab)}
                className={cn(
                  "px-4 py-2 rounded-lg font-medium transition-colors",
                  activeTab === tab.id
                    ? "bg-primary-600 text-white"
                    : "bg-gray-100 text-gray-600 hover:bg-gray-200"
                )}
              >
                {tab.icon} {tab.label}
              </button>
            ))}
            <button
              onClick={() => setActiveTab(null)}
              className="ml-auto px-4 py-2 rounded-lg text-gray-500 hover:bg-gray-100"
            >
              ← Späť na hlavnú stránku
            </button>
          </div>

          {/* Tab content */}
          {activeTab === "radar" && <OpportunityRadar />}
          {activeTab === "calculator" && <ProfitCalculator />}
          {activeTab === "grants" && <GrantMatcher />}
          {activeTab === "guide" && <StartupGuide />}
        </main>
      ) : (
        // Landing page content
        <>
          {/* Hero */}
          <section className="relative overflow-hidden">
            <div className="absolute inset-0 bg-gradient-to-br from-primary-50 via-white to-accent-50" />
            <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 lg:py-28">
              <div className="text-center max-w-4xl mx-auto">
                <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-gray-900 mb-6">
                  Nájdite{" "}
                  <span className="gradient-text">najziskovejší</span>{" "}
                  vedľajší príjem vo vašom regióne
                </h1>
                <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
                  Data-driven platforma, ktorá analyzuje trh a pomáha vám nájsť
                  najlepšie príležitosti pre side hustle na Slovensku.
                </p>
                <div className="flex flex-col sm:flex-row gap-4 justify-center">
                  <Button
                    variant="primary"
                    size="lg"
                    onClick={() => setActiveTab("radar")}
                  >
                    Spustiť Radar zadarmo
                  </Button>
                  <Button
                    variant="secondary"
                    size="lg"
                    onClick={() => setActiveTab("calculator")}
                  >
                    Vyskúšať kalkulačku
                  </Button>
                </div>
              </div>
            </div>
          </section>

          {/* Stats */}
          <section className="bg-primary-600 py-12">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
              <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
                {STATS.map((stat) => (
                  <div key={stat.label} className="text-center">
                    <p className="text-3xl font-bold text-white">
                      {typeof stat.value === "number"
                        ? formatNumber(stat.value)
                        : stat.value}
                    </p>
                    <p className="text-primary-100 mt-1">{stat.label}</p>
                  </div>
                ))}
              </div>
            </div>
          </section>

          {/* Features */}
          <section className="py-20 bg-white">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
              <div className="text-center mb-16">
                <h2 className="text-3xl font-bold text-gray-900 mb-4">
                  Všetko čo potrebujete na štart
                </h2>
                <p className="text-gray-600 max-w-2xl mx-auto">
                  Side Hustle Radar kombinuje dáta z verejných registrov a
                  poskytuje vám komplexný prehľad o príležitostiach na trhu.
                </p>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                {FEATURES.map((feature, idx) => (
                  <Card
                    key={idx}
                    variant="hover"
                    className="cursor-pointer"
                    onClick={() =>
                      setActiveTab(
                        ["radar", "calculator", "grants", "guide"][idx] as Tab
                      )
                    }
                  >
                    <CardContent className="p-6 text-center">
                      <div className="text-4xl mb-4">{feature.icon}</div>
                      <h3 className="font-semibold text-gray-900 mb-2">
                        {feature.title}
                      </h3>
                      <p className="text-sm text-gray-600">
                        {feature.description}
                      </p>
                    </CardContent>
                  </Card>
                ))}
              </div>
            </div>
          </section>

          {/* How it works */}
          <section className="py-20 bg-gray-50">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
              <div className="text-center mb-16">
                <h2 className="text-3xl font-bold text-gray-900 mb-4">
                  Ako to funguje?
                </h2>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
                {[
                  {
                    step: 1,
                    title: "Vyberte región",
                    desc: "Zvoľte si kraj alebo okres, kde chcete podnikať",
                  },
                  {
                    step: 2,
                    title: "Prezrite príležitosti",
                    desc: "Opportunity Score vám ukáže najlepšie side hustles",
                  },
                  {
                    step: 3,
                    title: "Spočítajte zisk",
                    desc: "Kalkulačka vypočíta čistý zisk po odvodoch",
                  },
                ].map((item) => (
                  <div key={item.step} className="text-center">
                    <div className="w-16 h-16 bg-primary-600 text-white rounded-full flex items-center justify-center text-2xl font-bold mx-auto mb-4">
                      {item.step}
                    </div>
                    <h3 className="font-semibold text-gray-900 mb-2">
                      {item.title}
                    </h3>
                    <p className="text-gray-600">{item.desc}</p>
                  </div>
                ))}
              </div>
            </div>
          </section>

          {/* Pricing */}
          <section className="py-20 bg-white">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
              <div className="text-center mb-16">
                <h2 className="text-3xl font-bold text-gray-900 mb-4">
                  Jednoduché ceny
                </h2>
                <p className="text-gray-600">
                  Začnite zadarmo, upgrade kedykoľvek
                </p>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-5xl mx-auto">
                {PRICING.map((plan) => (
                  <Card
                    key={plan.name}
                    className={cn(
                      "relative",
                      plan.highlighted &&
                        "ring-2 ring-primary-500 shadow-xl scale-105"
                    )}
                  >
                    {plan.highlighted && (
                      <div className="absolute -top-4 left-1/2 -translate-x-1/2 bg-primary-600 text-white px-4 py-1 rounded-full text-sm font-medium">
                        Najpopulárnejší
                      </div>
                    )}
                    <CardContent className="p-6 text-center">
                      <h3 className="font-bold text-gray-900 mb-2">
                        {plan.name}
                      </h3>
                      <div className="mb-6">
                        <span className="text-4xl font-bold text-gray-900">
                          {plan.price}
                        </span>
                        <span className="text-gray-500">{plan.period}</span>
                      </div>
                      <ul className="space-y-3 mb-6 text-left">
                        {plan.features.map((feature, idx) => (
                          <li key={idx} className="flex items-center gap-2">
                            <span className="text-green-500">✓</span>
                            <span className="text-gray-600">{feature}</span>
                          </li>
                        ))}
                      </ul>
                      <Button
                        variant={plan.highlighted ? "primary" : "secondary"}
                        className="w-full"
                      >
                        {plan.price === "€0" ? "Začať zadarmo" : "Vybrať plán"}
                      </Button>
                    </CardContent>
                  </Card>
                ))}
              </div>
            </div>
          </section>

          {/* CTA */}
          <section className="py-20 bg-gradient-to-br from-primary-600 to-primary-700">
            <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
              <h2 className="text-3xl font-bold text-white mb-4">
                Pripravený začať?
              </h2>
              <p className="text-primary-100 mb-8 text-lg">
                Pridajte sa k tisíckam Slovákov, ktorí objavujú najlepšie
                príležitosti pre vedľajší príjem.
              </p>
              <Button
                variant="secondary"
                size="lg"
                onClick={() => setActiveTab("radar")}
                className="bg-white text-primary-600 hover:bg-gray-100"
              >
                Spustiť Radar zadarmo
              </Button>
            </div>
          </section>

          {/* Footer */}
          <footer className="bg-gray-900 text-gray-400 py-12">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
              <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
                <div>
                  <h4 className="text-white font-semibold mb-4">Produkt</h4>
                  <ul className="space-y-2">
                    <li>
                      <a href="#" className="hover:text-white">
                        Opportunity Radar
                      </a>
                    </li>
                    <li>
                      <a href="#" className="hover:text-white">
                        Profit Kalkulačka
                      </a>
                    </li>
                    <li>
                      <a href="#" className="hover:text-white">
                        Grant Matcher
                      </a>
                    </li>
                    <li>
                      <a href="#" className="hover:text-white">
                        Startup Guide
                      </a>
                    </li>
                  </ul>
                </div>
                <div>
                  <h4 className="text-white font-semibold mb-4">Zdroje</h4>
                  <ul className="space-y-2">
                    <li>
                      <a href="#" className="hover:text-white">
                        Blog
                      </a>
                    </li>
                    <li>
                      <a href="#" className="hover:text-white">
                        API Dokumentácia
                      </a>
                    </li>
                    <li>
                      <a href="#" className="hover:text-white">
                        FAQ
                      </a>
                    </li>
                  </ul>
                </div>
                <div>
                  <h4 className="text-white font-semibold mb-4">Spoločnosť</h4>
                  <ul className="space-y-2">
                    <li>
                      <a href="#" className="hover:text-white">
                        O nás
                      </a>
                    </li>
                    <li>
                      <a href="#" className="hover:text-white">
                        Kontakt
                      </a>
                    </li>
                    <li>
                      <a href="#" className="hover:text-white">
                        Kariéra
                      </a>
                    </li>
                  </ul>
                </div>
                <div>
                  <h4 className="text-white font-semibold mb-4">Právne</h4>
                  <ul className="space-y-2">
                    <li>
                      <a href="#" className="hover:text-white">
                        Podmienky použitia
                      </a>
                    </li>
                    <li>
                      <a href="#" className="hover:text-white">
                        Ochrana súkromia
                      </a>
                    </li>
                    <li>
                      <a href="#" className="hover:text-white">
                        GDPR
                      </a>
                    </li>
                  </ul>
                </div>
              </div>
              <div className="mt-12 pt-8 border-t border-gray-800 flex flex-col md:flex-row items-center justify-between">
                <div className="flex items-center gap-2 mb-4 md:mb-0">
                  <span className="text-2xl">📡</span>
                  <span className="font-bold text-white">Side Hustle Radar</span>
                </div>
                <p className="text-sm">
                  © 2025 Side Hustle Radar. Všetky práva vyhradené.
                </p>
              </div>
            </div>
          </footer>
        </>
      )}
    </div>
  );
}
