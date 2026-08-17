from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any

class GoalTargets(BaseModel):
    professional: float = Field(0.90, ge=0.0, le=1.0)
    approachable: float = Field(0.85, ge=0.0, le=1.0)
    confidence: float = Field(0.70, ge=0.0, le=1.0)
    creativity: float = Field(0.35, ge=0.0, le=1.0)
    minimal: float = Field(0.60, ge=0.0, le=1.0)

class UserContext(BaseModel):
    occasion: str = "job_interview"  # job_interview, wedding, date, presentation, custom
    occasion_label: str = "Job Interview"
    occasion_description: Optional[str] = "Job Interview — Professional & Approachable"
    goals: GoalTargets = Field(default_factory=GoalTargets)
    user_model_id: str = "demo_user"
    user_model_name: str = "Demo User"
    user_photo_url: str = "/static/models/model_sarah.png"

class CatalogProduct(BaseModel):
    id: str
    name: str
    category: str  # blazer, shirt, trousers, dress, shoes
    brand: str
    color: str
    silhouette: str  # rigid_structured, soft_tailored, relaxed_unstructured, minimal_drape
    fabric: str
    formality: float
    approachability: float
    professionalism: float
    confidence: float
    creativity: float
    minimalism: float
    price: int
    image_url: str
    vto_render_url: str
    description: str
    style_tags: List[str] = []
    trade_offs: Dict[str, str] = {}

class MetricBreakdown(BaseModel):
    goal_match: float
    occasion_match: float
    style_coherence: float
    preference_alignment: float
    professional_score: float
    approachable_score: float
    visual_coherence_score: float

class VisualSignal(BaseModel):
    status: str  # pass, warn, fail
    label: str
    detail: str

class VisualDiagnosis(BaseModel):
    primary_issue: str
    friction_variable: str  # silhouette, color, formality, layering
    explanation: str
    signals: List[VisualSignal]
    hypothesis: str

class SimulationResult(BaseModel):
    id: str
    context: UserContext
    product: CatalogProduct
    vto_image_url: str
    total_score: int
    breakdown: MetricBreakdown
    diagnosis: VisualDiagnosis
    agent_stages: List[Dict[str, str]]
    created_at: str
    is_counterfactual_available: bool = True

class CandidateEvaluation(BaseModel):
    candidate_id: str
    product: CatalogProduct
    vto_image_url: str
    score: int
    score_delta: int
    key_change: str
    preserved_elements: List[str]
    professional_score: float
    approachable_score: float
    is_winner: bool = False
    rationale: str

class CounterfactualResult(BaseModel):
    simulation_id: str
    baseline_score: int
    winning_score: int
    improvement_delta: int
    identified_bottleneck: str
    optimization_goal: str
    candidates: List[CandidateEvaluation]
    winning_candidate: CandidateEvaluation
    changed_attributes: List[str]
    preserved_attributes: List[str]
    agent_reasoning: str
    proof_summary: str

class TryOnRequest(BaseModel):
    user_context: Optional[UserContext] = None
    product_id: str = "prod_black_structured_blazer"
    user_model_id: str = "demo_user"
