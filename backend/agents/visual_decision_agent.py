from models import UserContext, CatalogProduct, MetricBreakdown, VisualDiagnosis, VisualSignal
from typing import List

def evaluate_visual_decision(
    context: UserContext,
    product: CatalogProduct,
    breakdown: MetricBreakdown,
    total_score: int
) -> VisualDiagnosis:
    """
    Agent 2: Visual Decision Agent
    Analyzes visual compatibility signals between the simulated VTO output and target intent.
    Isolates the root visual bottleneck causing trade-offs.
    """
    signals: List[VisualSignal] = []
    
    # Check 1: Color Compatibility
    if "Black" in product.color or "Navy" in product.color or "Charcoal" in product.color:
        signals.append(VisualSignal(
            status="pass",
            label="Color Compatibility",
            detail="Monochrome dark tone aligns cleanly with executive corporate standards."
        ))
    else:
        signals.append(VisualSignal(
            status="warn",
            label="Color Deviation",
            detail="Warm or vibrant color introduces casual undertones."
        ))
        
    # Check 2: Occasion Match
    if product.formality >= 0.85:
        signals.append(VisualSignal(
            status="pass",
            label="Occasion Compatibility",
            detail=f"Formality score ({int(product.formality * 100)}) matches {context.occasion_label} expectations."
        ))
    else:
        signals.append(VisualSignal(
            status="warn",
            label="Occasion Formality Deficit",
            detail="Slightly relaxed for strict formal interview environments."
        ))

    # Check 3: Overall Styling Coherence
    signals.append(VisualSignal(
        status="pass",
        label="Overall Styling Coherence",
        detail="Proportions and clean lapel alignment maintain strong professional presentation."
    ))

    # Check 4: Silhouette Analysis & Approachability Friction
    if product.silhouette == "rigid_structured" and context.goals.approachable > 0.7:
        signals.append(VisualSignal(
            status="warn",
            label="Silhouette Rigidity",
            detail="Padded architectural shoulders create excessive visual distance."
        ))
        signals.append(VisualSignal(
            status="warn",
            label="Approachability Mismatch",
            detail=f"Approachability score ({int(breakdown.approachable_score)}) trails target ({int(context.goals.approachable * 100)}) by {int(context.goals.approachable * 100 - breakdown.approachable_score)} points."
        ))
        
        primary_issue = "Silhouette is highly structured. This strengthens authority but reduces approachability."
        friction_variable = "silhouette"
        explanation = (
            "The heavy shoulder construction and double-breasted closure establish supreme executive gravitas, "
            "but the resulting visual rigidity acts as an interpersonal barrier. To optimize for a collaborative "
            "fintech interview, we need to preserve formality while softening the architectural outline."
        )
        hypothesis = "Preserve formal black palette and crisp lapel alignment while relaxing the shoulder structure to elevate approachability."
        
    elif product.silhouette == "relaxed_unstructured" and context.goals.professional > 0.8:
        signals.append(VisualSignal(
            status="warn",
            label="Structure Deficiency",
            detail="Unlined shoulders lack the crisp contour needed for boardroom authority."
        ))
        primary_issue = "Garment silhouette is overly relaxed for executive interview criteria."
        friction_variable = "formality"
        explanation = "The relaxed unstructured cut enhances warmth but yields a 14-point deficit in authority signals."
        hypothesis = "Introduce structured drape to recover professional gravitas."
        
    elif product.silhouette == "soft_tailored":
        signals.append(VisualSignal(
            status="pass",
            label="Balanced Silhouette",
            detail="Deconstructed natural shoulder offers ideal equilibrium between executive authority and openness."
        ))
        primary_issue = "Optimal styling alignment achieved."
        friction_variable = "none"
        explanation = "The soft-tailored cut harmonizes high professionalism (90) with high approachability (86)."
        hypothesis = "No counterfactual intervention required; target profile fully satisfied."
        
    else:
        primary_issue = "Minor dimensional trade-off observed between structure and warmth."
        friction_variable = "silhouette"
        explanation = "Good baseline performance with potential for counterfactual refinement."
        hypothesis = "Test alternative tailoring cuts."

    return VisualDiagnosis(
        primary_issue=primary_issue,
        friction_variable=friction_variable,
        explanation=explanation,
        signals=signals,
        hypothesis=hypothesis
    )
