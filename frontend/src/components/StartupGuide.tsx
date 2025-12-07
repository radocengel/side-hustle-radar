"use client";

import { useState } from "react";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/Card";
import { Button } from "@/components/ui/Button";
import { cn } from "@/lib/utils";

interface Step {
  id: number;
  title: string;
  description: string;
  details: string[];
  duration: string;
  cost: string;
  tips: string[];
  completed: boolean;
}

const STARTUP_STEPS: Step[] = [
  {
    id: 1,
    title: "Rozhodnutie o type podnikania",
    description: "Vyberte si medzi živnosťou a s.r.o.",
    details: [
      "Živnosť - jednoduchšie založenie, nižšie náklady, osobné ručenie",
      "s.r.o. - vyššie náklady na založenie, ručenie do výšky vkladu",
      "Pre side hustle odporúčame začať so živnosťou",
    ],
    duration: "1 deň",
    cost: "€0",
    tips: [
      "Pre začiatok je živnosť ideálna voľba",
      "Na s.r.o. môžete prejsť neskôr",
    ],
    completed: false,
  },
  {
    id: 2,
    title: "Ohlásenie živnosti",
    description: "Podajte ohlásenie na okresnom úrade alebo elektronicky",
    details: [
      "Elektronicky cez slovensko.sk (rýchlejšie, lacnejšie)",
      "Osobne na okresnom úrade, odbor živnostenského podnikania",
      "Potrebujete: OP, výpis z registra trestov (získa úrad), doklad o odbornej spôsobilosti (ak je potrebný)",
    ],
    duration: "1-3 dni",
    cost: "€5 elektronicky / €15 osobne",
    tips: [
      "Elektronické podanie je lacnejšie a rýchlejšie",
      "Voľné živnosti nevyžadujú odbornú spôsobilosť",
    ],
    completed: false,
  },
  {
    id: 3,
    title: "Registrácia na daňovom úrade",
    description: "Získajte DIČ (daňové identifikačné číslo)",
    details: [
      "Automatická registrácia pri ohlásení živnosti",
      "DIČ dostanete do 30 dní",
      "Pre IČ DPH - dobrovoľná registrácia alebo povinná pri obrate > €49,790/rok",
    ],
    duration: "Automaticky",
    cost: "€0",
    tips: [
      "DIČ potrebujete na faktúry",
      "DPH registráciu zvážte pri B2B klientoch",
    ],
    completed: false,
  },
  {
    id: 4,
    title: "Prihlásenie na zdravotnú poisťovňu",
    description: "Oznámte zmenu platiteľa poistného",
    details: [
      "Do 8 dní od začiatku podnikania",
      "Elektronicky alebo osobne vo vašej zdravotnej poisťovni",
      "Potrebujete: živnostenský list, OP",
    ],
    duration: "1 deň",
    cost: "€0",
    tips: [
      "Ak máte zamestnanie, poisťovňa za vás platí minimum",
      "Ako SZČO platíte minimálne €97.80/mes (2025)",
    ],
    completed: false,
  },
  {
    id: 5,
    title: "Sociálna poisťovňa",
    description: "Registrácia je povinná len pri vyššom obrate",
    details: [
      "Prvý rok neplatíte (ak je to vaša prvá živnosť)",
      "Povinnosť vzniká ak ročný príjem > €7,824",
      "Registrácia a platenie od júla nasledujúceho roku",
    ],
    duration: "Automaticky",
    cost: "€0 (prvý rok)",
    tips: [
      "Sledujte príjmový limit €7,824",
      "Minimálne odvody sú €216.13/mes (2025)",
    ],
    completed: false,
  },
  {
    id: 6,
    title: "Založenie podnikateľského účtu",
    description: "Oddeľte osobné a firemné financie",
    details: [
      "Nie je povinné, ale silne odporúčané",
      "Porovnajte ponuky bánk - niektoré sú zadarmo",
      "Zvážte aj online banky (Fio, mBank)",
    ],
    duration: "1-3 dni",
    cost: "€0-10/mes",
    tips: [
      "Fio banka ponúka účet zadarmo",
      "Oddelené financie uľahčujú účtovníctvo",
    ],
    completed: false,
  },
  {
    id: 7,
    title: "Nastavenie fakturovania",
    description: "Vyberte si nástroj na vystavovanie faktúr",
    details: [
      "Povinné náležitosti faktúry: IČO, DIČ, číslo faktúry, dátum...",
      "Bezplatné nástroje: Superfaktúra, iDoklad (základná verzia)",
      "Alebo jednoduché Excel/Google Sheets šablóny",
    ],
    duration: "1 hodina",
    cost: "€0-10/mes",
    tips: [
      "Superfaktúra má free tier do 5 faktúr/mes",
      "Faktúry archivujte 10 rokov",
    ],
    completed: false,
  },
  {
    id: 8,
    title: "Prvý zákazník!",
    description: "Získajte prvú zákazku a začnite zarábať",
    details: [
      "Využite existujúce kontakty a network",
      "Založte profil na portáloch (123dopyt, jaspravim)",
      "Vytvorte jednoduchú webstránku alebo LinkedIn profil",
    ],
    duration: "Priebežne",
    cost: "€0+",
    tips: [
      "Prvých zákazníkov hľadajte vo svojom okolí",
      "Odporúčania sú najlepší marketing",
    ],
    completed: false,
  },
];

export function StartupGuide() {
  const [steps, setSteps] = useState(STARTUP_STEPS);
  const [expandedStep, setExpandedStep] = useState<number | null>(1);

  const toggleStep = (stepId: number) => {
    setExpandedStep(expandedStep === stepId ? null : stepId);
  };

  const markCompleted = (stepId: number) => {
    setSteps(
      steps.map((step) =>
        step.id === stepId ? { ...step, completed: !step.completed } : step
      )
    );
  };

  const completedCount = steps.filter((s) => s.completed).length;
  const progress = (completedCount / steps.length) * 100;

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-gray-900">Startup Guide</h2>
        <p className="text-gray-600">
          Krok za krokom sprievodca založením živnosti na Slovensku
        </p>
      </div>

      {/* Progress */}
      <Card>
        <CardContent className="p-6">
          <div className="flex items-center justify-between mb-2">
            <span className="font-medium text-gray-900">Váš postup</span>
            <span className="text-sm text-gray-600">
              {completedCount} z {steps.length} krokov
            </span>
          </div>
          <div className="w-full h-3 bg-gray-200 rounded-full overflow-hidden">
            <div
              className="h-full bg-gradient-to-r from-primary-500 to-primary-600 rounded-full transition-all duration-500"
              style={{ width: `${progress}%` }}
            />
          </div>
          {completedCount === steps.length && (
            <p className="mt-3 text-green-600 font-medium">
              Gratulujeme! Všetky kroky sú dokončené!
            </p>
          )}
        </CardContent>
      </Card>

      {/* Steps */}
      <div className="space-y-3">
        {steps.map((step) => (
          <Card
            key={step.id}
            variant="bordered"
            className={cn(
              "transition-all duration-200",
              step.completed && "bg-green-50 border-green-200"
            )}
          >
            <div
              className="p-4 cursor-pointer"
              onClick={() => toggleStep(step.id)}
            >
              <div className="flex items-center gap-4">
                {/* Step number / checkbox */}
                <button
                  onClick={(e) => {
                    e.stopPropagation();
                    markCompleted(step.id);
                  }}
                  className={cn(
                    "w-10 h-10 rounded-full flex items-center justify-center font-bold transition-colors",
                    step.completed
                      ? "bg-green-500 text-white"
                      : "bg-primary-100 text-primary-600 hover:bg-primary-200"
                  )}
                >
                  {step.completed ? "✓" : step.id}
                </button>

                {/* Step info */}
                <div className="flex-1">
                  <h3
                    className={cn(
                      "font-semibold",
                      step.completed ? "text-green-700" : "text-gray-900"
                    )}
                  >
                    {step.title}
                  </h3>
                  <p className="text-sm text-gray-600">{step.description}</p>
                </div>

                {/* Meta info */}
                <div className="hidden sm:flex items-center gap-4 text-sm text-gray-500">
                  <span>⏱ {step.duration}</span>
                  <span>💰 {step.cost}</span>
                </div>

                {/* Expand icon */}
                <svg
                  className={cn(
                    "w-5 h-5 text-gray-400 transition-transform",
                    expandedStep === step.id && "rotate-180"
                  )}
                  fill="none"
                  viewBox="0 0 24 24"
                  stroke="currentColor"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M19 9l-7 7-7-7"
                  />
                </svg>
              </div>
            </div>

            {/* Expanded content */}
            {expandedStep === step.id && (
              <div className="px-4 pb-4 pt-0">
                <div className="ml-14 space-y-4">
                  {/* Details */}
                  <div>
                    <h4 className="text-sm font-medium text-gray-700 mb-2">
                      Čo potrebujete:
                    </h4>
                    <ul className="space-y-1">
                      {step.details.map((detail, idx) => (
                        <li
                          key={idx}
                          className="text-sm text-gray-600 flex items-start gap-2"
                        >
                          <span className="text-primary-500 mt-1">•</span>
                          {detail}
                        </li>
                      ))}
                    </ul>
                  </div>

                  {/* Tips */}
                  <div className="p-3 bg-yellow-50 rounded-lg">
                    <h4 className="text-sm font-medium text-yellow-800 mb-2">
                      💡 Tipy
                    </h4>
                    <ul className="space-y-1">
                      {step.tips.map((tip, idx) => (
                        <li key={idx} className="text-sm text-yellow-700">
                          {tip}
                        </li>
                      ))}
                    </ul>
                  </div>

                  {/* Mobile meta */}
                  <div className="sm:hidden flex items-center gap-4 text-sm text-gray-500">
                    <span>⏱ {step.duration}</span>
                    <span>💰 {step.cost}</span>
                  </div>

                  {/* Actions */}
                  <div className="flex gap-2">
                    <Button
                      variant={step.completed ? "secondary" : "primary"}
                      size="sm"
                      onClick={() => markCompleted(step.id)}
                    >
                      {step.completed ? "Označiť ako nedokončené" : "Označiť ako dokončené"}
                    </Button>
                  </div>
                </div>
              </div>
            )}
          </Card>
        ))}
      </div>

      {/* Resources */}
      <Card>
        <CardHeader>
          <CardTitle>Užitočné odkazy</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            {[
              { name: "slovensko.sk", desc: "Elektronické podania", url: "#" },
              { name: "Finančná správa", desc: "Daňové záležitosti", url: "#" },
              { name: "Sociálna poisťovňa", desc: "Odvody a poistenie", url: "#" },
              { name: "VšZP / Dôvera / Union", desc: "Zdravotné poisťovne", url: "#" },
            ].map((link) => (
              <a
                key={link.name}
                href={link.url}
                className="p-3 border border-gray-200 rounded-lg hover:bg-gray-50 transition-colors"
              >
                <p className="font-medium text-primary-600">{link.name}</p>
                <p className="text-sm text-gray-500">{link.desc}</p>
              </a>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
