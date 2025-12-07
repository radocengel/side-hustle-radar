/**
 * API client for Side Hustle Radar backend
 */

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

interface FetchOptions extends RequestInit {
  params?: Record<string, string | number | boolean | undefined>;
}

async function apiFetch<T>(
  endpoint: string,
  options: FetchOptions = {}
): Promise<T> {
  const { params, ...fetchOptions } = options;

  let url = `${API_BASE}${endpoint}`;

  if (params) {
    const searchParams = new URLSearchParams();
    Object.entries(params).forEach(([key, value]) => {
      if (value !== undefined) {
        searchParams.append(key, String(value));
      }
    });
    const queryString = searchParams.toString();
    if (queryString) {
      url += `?${queryString}`;
    }
  }

  const response = await fetch(url, {
    ...fetchOptions,
    headers: {
      "Content-Type": "application/json",
      ...fetchOptions.headers,
    },
  });

  if (!response.ok) {
    throw new Error(`API Error: ${response.status} ${response.statusText}`);
  }

  return response.json();
}

// Opportunities API
export const opportunitiesApi = {
  list: (params?: {
    region_id?: number;
    category_id?: number;
    min_score?: number;
    sort_by?: string;
    limit?: number;
    offset?: number;
  }) => apiFetch<Opportunity[]>("/api/v1/opportunities/", { params }),

  getHeatmap: (hustle_type_id?: number) =>
    apiFetch<HeatmapData>("/api/v1/opportunities/heatmap", {
      params: { hustle_type_id },
    }),

  getDetail: (id: number) =>
    apiFetch<OpportunityDetail>(`/api/v1/opportunities/${id}`),

  calculateScore: (params: ScoreParams) =>
    apiFetch<ScoreResult>("/api/v1/opportunities/calculate-score", { params }),
};

// Calculator API
export const calculatorApi = {
  calculateProfit: (data: ProfitCalculationInput) =>
    apiFetch<ProfitResult>("/api/v1/calculator/profit", {
      method: "POST",
      body: JSON.stringify(data),
    }),

  quickCalculate: (params: {
    monthly_revenue: number;
    monthly_expenses?: number;
    business_form?: string;
    expense_type?: string;
    compare_salary?: number;
  }) => apiFetch<QuickProfitResult>("/api/v1/calculator/quick", { params }),

  getThresholds: () => apiFetch<TaxThresholds>("/api/v1/calculator/thresholds"),

  compareScenarios: (monthly_revenue: number) =>
    apiFetch<ScenariosComparison>("/api/v1/calculator/compare", {
      params: { monthly_revenue },
    }),
};

// Grants API
export const grantsApi = {
  list: (params?: {
    grant_type?: string;
    status?: string;
    min_amount?: number;
    max_amount?: number;
  }) => apiFetch<Grant[]>("/api/v1/grants/", { params }),

  match: (params: GrantMatchParams) =>
    apiFetch<GrantMatch[]>("/api/v1/grants/match", { params }),

  getRecommendations: (params: GrantMatchParams) =>
    apiFetch<GrantRecommendations>("/api/v1/grants/recommendations", { params }),

  getDetail: (id: number) => apiFetch<GrantDetail>(`/api/v1/grants/${id}`),
};

// Hustles API
export const hustlesApi = {
  getCategories: () =>
    apiFetch<HustleCategory[]>("/api/v1/hustles/categories"),

  getTypes: (params?: { category_id?: number; search?: string }) =>
    apiFetch<HustleType[]>("/api/v1/hustles/types", { params }),

  getDetail: (id: number) =>
    apiFetch<HustleTypeDetail>(`/api/v1/hustles/types/${id}`),

  getTrending: (limit?: number) =>
    apiFetch<TrendingHustle[]>("/api/v1/hustles/trending", { params: { limit } }),
};

// Regions API
export const regionsApi = {
  list: (params?: { type?: string; parent_id?: number }) =>
    apiFetch<Region[]>("/api/v1/regions/", { params }),

  getKraje: () => apiFetch<RegionWithChildren[]>("/api/v1/regions/kraje"),

  getDetail: (id: number) => apiFetch<RegionDetail>(`/api/v1/regions/${id}`),

  getOpportunities: (id: number, limit?: number) =>
    apiFetch<RegionOpportunities>(`/api/v1/regions/${id}/opportunities`, {
      params: { limit },
    }),
};

// Stats API
export const statsApi = {
  getPlatformStats: () => apiFetch<PlatformStats>("/api/v1/stats"),
};

// Types
export interface Opportunity {
  id: number;
  hustle_type_id: number;
  hustle_type_name: string;
  hustle_type_name_sk: string;
  region_id: number;
  region_name: string;
  opportunity_score: number;
  rank_in_region?: number;
  estimated_monthly_revenue?: number;
  estimated_monthly_profit?: number;
  calculated_at: string;
}

export interface OpportunityDetail extends Opportunity {
  demand_score: number;
  competition_score: number;
  profitability_score: number;
  trend_score: number;
  barrier_score: number;
  confidence: number;
  competitor_count: number;
  competitors_per_10k: number;
  demand_count_30d: number;
  demand_trend_12m: number;
}

export interface HeatmapData {
  regions: MapPoint[];
  min_score: number;
  max_score: number;
  hustle_type_id?: number;
}

export interface MapPoint {
  region_id: number;
  region_code: string;
  region_name: string;
  lat: number;
  lng: number;
  top_score: number;
  top_hustle_name: string;
  opportunity_count: number;
}

export interface ScoreParams {
  demand_count: number;
  providers_per_10k: number;
  estimated_margin: number;
  demand_trend: number;
  startup_cost?: number;
  requires_license?: boolean;
  requires_education?: boolean;
  requires_experience?: boolean;
  requires_equipment?: boolean;
}

export interface ScoreResult {
  opportunity_score: number;
  interpretation: string;
  components: {
    demand: number;
    competition: number;
    profitability: number;
    trend: number;
    barriers: number;
  };
  confidence: number;
}

export interface ProfitCalculationInput {
  monthly_revenue: number;
  monthly_expenses: number;
  business_form: "zivnost" | "sro";
  expense_type: "pausal" | "skutocne";
  has_other_employment?: boolean;
  is_vat_payer?: boolean;
  compare_with_employment?: boolean;
  equivalent_gross_salary?: number;
}

export interface ProfitResult {
  annual_revenue: number;
  annual_expenses: number;
  annual_profit_gross: number;
  annual_profit_net: number;
  monthly_revenue: number;
  monthly_expenses: number;
  monthly_profit_gross: number;
  monthly_profit_net: number;
  effective_tax_rate: number;
  hourly_rate_equivalent: number;
  minimum_monthly_odvody: number;
  break_even_revenue: number;
  recommendations: string[];
  tax_breakdown: TaxBreakdown;
  employment_comparison?: EmploymentComparison;
  is_more_profitable_than_employment?: boolean;
}

export interface TaxBreakdown {
  annual_revenue: number;
  monthly_revenue: number;
  deductible_expenses: number;
  expense_method: string;
  tax_base: number;
  nezdanitelna_cast: number;
  adjusted_tax_base: number;
  income_tax_rate: number;
  income_tax: number;
  health_insurance: number;
  health_insurance_monthly: number;
  social_insurance: number;
  social_insurance_monthly: number;
  social_insurance_applies: boolean;
  total_tax_burden: number;
  effective_tax_rate: number;
}

export interface EmploymentComparison {
  gross_salary: number;
  net_salary: number;
  employer_cost: number;
  employee_tax_burden: number;
  effective_rate: number;
}

export interface QuickProfitResult {
  monthly_revenue: number;
  monthly_profit_net: number;
  effective_tax_rate: string;
  hourly_rate: string;
  minimum_odvody: string;
  tax_breakdown: {
    income_tax: number;
    health_insurance: number;
    social_insurance: number;
  };
  recommendations: string[];
}

export interface TaxThresholds {
  year: number;
  income_tax: {
    rate_15_percent_up_to: number;
    rate_19_percent_up_to: number;
    rate_25_percent_above: number;
  };
  health_insurance: {
    rate: string;
    minimum_monthly: number;
  };
  social_insurance: {
    rate: string;
    minimum_monthly: number;
    revenue_threshold: number;
  };
  pausal_expenses: {
    rate: string;
    maximum: number;
  };
  non_taxable_amount: number;
  minimum_wage: number;
  combined_minimum_odvody: number;
}

export interface ScenariosComparison {
  monthly_revenue: number;
  scenarios: Record<string, ScenarioResult>;
  recommended: {
    key: string;
    name: string;
    reason: string;
  };
}

export interface ScenarioResult {
  name: string;
  monthly_profit_net: number;
  effective_tax_rate: number;
}

export interface Grant {
  id: number;
  name: string;
  name_sk: string;
  grant_type: string;
  status: string;
  min_amount?: number;
  max_amount?: number;
  application_deadline?: string;
  provider?: string;
}

export interface GrantMatch {
  grant: Grant;
  match_score: number;
  eligible: boolean;
  missing_requirements: string[];
  notes?: string;
}

export interface GrantMatchParams {
  region_code?: string;
  hustle_type_id?: number;
  is_unemployed?: boolean;
  unemployment_months?: number;
  has_existing_business?: boolean;
  business_age_months?: number;
  only_eligible?: boolean;
  limit?: number;
}

export interface GrantRecommendations {
  criteria: {
    region?: string;
    hustle_type_id?: number;
    unemployed: boolean;
  };
  recommendations: GrantMatch[];
  total_available: number;
}

export interface GrantDetail extends Grant {
  description?: string;
  description_sk?: string;
  requirements: { description_sk: string; is_mandatory: boolean }[];
  application_steps: string[];
}

export interface HustleCategory {
  id: number;
  name: string;
  name_sk: string;
  icon?: string;
  total_businesses: number;
  trend: string;
}

export interface HustleType {
  id: number;
  category_id: number;
  name: string;
  name_sk: string;
  avg_hourly_rate?: number;
  min_price?: number;
  max_price?: number;
  entry_barrier_score: number;
}

export interface HustleTypeDetail extends HustleType {
  typical_margin?: number;
  startup_cost_score: number;
  requires_license: boolean;
  requires_education: boolean;
  requires_experience: boolean;
  requires_equipment: boolean;
  category: HustleCategory;
  startup_checklist: ChecklistItem[];
}

export interface ChecklistItem {
  step: number;
  task: string;
  task_sk: string;
  required: boolean;
}

export interface TrendingHustle {
  category: string;
  trend: string;
  total_businesses: number;
  sample_hustles: string[];
}

export interface Region {
  id: number;
  name: string;
  code: string;
  type: string;
  parent_id?: number;
  population?: number;
  avg_salary?: number;
  unemployment_rate?: number;
  center_lat?: number;
  center_lng?: number;
}

export interface RegionWithChildren extends Region {
  children: Region[];
}

export interface RegionDetail extends Region {
  children: Region[];
  statistics: {
    total_businesses: number;
    new_businesses_30d: number;
    avg_business_age_years: number;
    top_categories: { name: string; count: number }[];
  };
}

export interface RegionOpportunities {
  region_id: number;
  total_opportunities: number;
  top_opportunities: Opportunity[];
}

export interface PlatformStats {
  total_hustle_types: number;
  total_regions: number;
  total_grants_available: number;
  active_users: number;
  market_data: {
    total_businesses_sk: number;
    new_businesses_yearly: number;
    avg_startup_success_rate: number;
  };
  top_trending_categories: { name: string; trend: string }[];
}
