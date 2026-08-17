export interface GoalTargets {
  professional: number;
  approachable: number;
  confidence: number;
  creativity: number;
  minimal: number;
}

export interface UserContext {
  occasion: string;
  occasion_label: string;
  occasion_description?: string;
  goals: GoalTargets;
  user_model_id: string;
  user_model_name: string;
  user_photo_url: string;
}

export interface CatalogProduct {
  id: string;
  name: string;
  category: string;
  brand: string;
  color: string;
  silhouette: string;
  fabric: string;
  formality: number;
  approachability: number;
  professionalism: number;
  confidence: number;
  creativity: number;
  minimalism: number;
  price: number;
  image_url: string;
  vto_render_url: string;
  description: string;
  style_tags: string[];
  trade_offs?: {
    advantage?: string;
    bottleneck?: string;
  };
}

export interface MetricBreakdown {
  goal_match: number;
  occasion_match: number;
  style_coherence: number;
  preference_alignment: number;
  professional_score: number;
  approachable_score: number;
  visual_coherence_score: number;
}

export interface VisualSignal {
  status: 'pass' | 'warn' | 'fail';
  label: string;
  detail: string;
}

export interface VisualDiagnosis {
  primary_issue: string;
  friction_variable: string;
  explanation: string;
  signals: VisualSignal[];
  hypothesis: string;
}

export interface AgentStage {
  id: string;
  label: string;
  status: 'pending' | 'active' | 'completed';
  detail: string;
}

export interface SimulationResult {
  id: string;
  context: UserContext;
  product: CatalogProduct;
  vto_image_url: string;
  total_score: number;
  breakdown: MetricBreakdown;
  diagnosis: VisualDiagnosis;
  agent_stages: AgentStage[];
  created_at: string;
  is_counterfactual_available: boolean;
}

export interface CandidateEvaluation {
  candidate_id: string;
  product: CatalogProduct;
  vto_image_url: string;
  score: number;
  score_delta: number;
  key_change: string;
  preserved_elements: string[];
  professional_score: number;
  approachable_score: number;
  is_winner: boolean;
  rationale: string;
}

export interface CounterfactualResult {
  simulation_id: string;
  baseline_score: number;
  winning_score: number;
  improvement_delta: number;
  identified_bottleneck: string;
  optimization_goal: string;
  candidates: CandidateEvaluation[];
  winning_candidate: CandidateEvaluation;
  changed_attributes: string[];
  preserved_attributes: string[];
  agent_reasoning: string;
  proof_summary: string;
}
