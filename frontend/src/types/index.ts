export type Role = 'ENTREPRENEUR' | 'INVESTOR' | 'ADMIN';

export interface User {
  id: number;
  email: string;
  full_name: string;
  phone?: string;
  role: Role;
  is_active: boolean;
  is_verified: boolean;
  preferred_language: string;
  created_at: string;
  business_id?: number;
  business_name?: string;
}

export interface Location {
  id: number;
  village: string;
  district: string;
  state: string;
  pincode?: string;
  latitude: number;
  longitude: number;
}

export interface Business {
  id: number;
  entrepreneur_id: number;
  name: string;
  category: string;
  stage: string;
  description?: string;
  established_year: number;
  employee_count: number;
  annual_revenue: number;
  monthly_revenue: number;
  monthly_expenses: number;
  funding_required: number;
  health_score: number;
  financial_score: number;
  inventory_score: number;
  market_demand_score: number;
  operational_score: number;
  funding_readiness_score: number;
  trust_score: number;
  is_verified: boolean;
  image_url?: string;
  location?: Location;
  created_at: string;
}

export interface HealthScore {
  overall_score: number;
  financial_health: number;
  inventory_health: number;
  customer_growth: number;
  market_demand: number;
  operational_efficiency: number;
  funding_readiness: number;
  recommendations: string[];
}

export type TransactionType = 'REVENUE' | 'EXPENSE';
export type PaymentMode = 'UPI' | 'CASH' | 'BANK_TRANSFER' | 'CREDIT' | 'CHEQUE';

export interface Transaction {
  id: number;
  business_id: number;
  type: TransactionType;
  amount: number;
  category: string;
  description?: string;
  payment_mode: PaymentMode;
  transaction_date: string;
  reference_id?: string;
  counterparty?: string;
  created_at: string;
}

export interface FinancialSummary {
  total_revenue: number;
  total_expenses: number;
  net_profit: number;
  profit_margin_pct: number;
  revenue_growth_pct: number;
  active_period: string;
  category_breakdown: Record<string, number>;
  monthly_trends: Array<{
    month: string;
    revenue: number;
    expenses: number;
    profit: number;
  }>;
}

export interface InventoryItem {
  id: number;
  business_id: number;
  item_name: string;
  category: string;
  current_quantity: number;
  unit: string;
  min_threshold: number;
  reorder_quantity: number;
  unit_cost: number;
  selling_price: number;
  supplier_name?: string;
  batch_number?: string;
  expiry_date?: string;
  demand_status: string;
  ai_recommendation?: string;
  is_low_stock: boolean;
  created_at: string;
  updated_at: string;
}

export interface Supplier {
  id: number;
  name: string;
  contact_person?: string;
  phone?: string;
  category: string;
  village: string;
  state: string;
  rating: number;
  is_verified: boolean;
  description?: string;
}

export interface Product {
  id: number;
  supplier_id: number;
  title: string;
  category: string;
  description?: string;
  price: number;
  unit: string;
  available_stock: number;
  rating: number;
  image_url?: string;
  delivery_time_days: number;
  is_active: boolean;
  supplier?: Supplier;
}

export interface Order {
  id: number;
  buyer_business_id: number;
  product_id: number;
  quantity: number;
  unit_price: number;
  total_amount: number;
  status: string;
  delivery_address?: string;
  created_at: string;
  product?: Product;
}

export interface BulkOrderMember {
  id: number;
  bulk_order_id: number;
  entrepreneur_id: number;
  pledged_quantity: number;
  estimated_savings: number;
  status: string;
  joined_at: string;
  entrepreneur_name?: string;
  village?: string;
}

export interface BulkOrder {
  id: number;
  cluster_id?: number;
  supplier_id?: number;
  title: string;
  category: string;
  standard_price: number;
  bulk_price: number;
  unit: string;
  target_quantity: number;
  current_quantity: number;
  progress_percentage: number;
  savings_per_unit: number;
  total_estimated_savings: number;
  deadline: string;
  status: string;
  description?: string;
  members?: BulkOrderMember[];
}

export interface GovernmentScheme {
  id: number;
  name: string;
  department: string;
  state: string;
  category: string;
  subsidy_percentage: number;
  max_support_amount: number;
  income_limit?: number;
  eligible_business_types: string;
  eligibility_criteria: string;
  required_documents: string;
  application_url?: string;
  description: string;
  is_active: boolean;
}

export interface SchemeMatch {
  id: number;
  business_id: number;
  scheme_id: number;
  match_score: number;
  why_matched: string;
  potential_benefit: string;
  status: string;
  created_at: string;
  scheme: GovernmentScheme;
}

export interface AIChatMessage {
  id: string;
  sender: 'user' | 'assistant';
  text: string;
  recommendations?: string[];
  actions?: Array<{ label: string; url: string }>;
  confidence?: number;
  provider?: string;
  timestamp: string;
}

export interface WeatherData {
  region: string;
  temperature_c: number;
  humidity_pct: number;
  condition: string;
  wind_kph: number;
  rain_probability_pct: number;
  risk_level: string;
  advisory: string;
  is_live: boolean;
}

export interface Investor {
  id: number;
  user_id: number;
  organization_name: string;
  investor_type: string;
  investment_budget: number;
  preferred_categories: string;
  preferred_states: string;
  min_expected_roi: number;
  active_deals_count: number;
}

export interface BusinessInvestorMatch {
  id: number;
  business_id: number;
  investor_id: number;
  match_percentage: number;
  status: string;
  match_reason: string;
  proposed_funding?: number;
  created_at: string;
  business?: Business;
}

export interface SHGGroup {
  id: number;
  name: string;
  village: string;
  district: string;
  state: string;
  bank_linked: boolean;
  bank_name: string;
  corpus_fund: number;
  monthly_contribution: number;
  total_loans_disbursed: number;
  repayment_rate: number;
  description: string;
  members_count: number;
  members: Array<{
    id: number;
    role_in_group: string;
    monthly_savings_paid: number;
    active_loan_amount: number;
    status: string;
    joined_at: string;
    entrepreneur_name: string;
    village: string;
  }>;
}

export interface NotificationItem {
  id: number;
  title: string;
  message: string;
  type: string;
  is_read: boolean;
  action_url?: string;
  created_at: string;
}
