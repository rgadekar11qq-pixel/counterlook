from models import UserContext, GoalTargets

def parse_user_intent(
    occasion: str = "job_interview",
    occasion_label: str = "Job Interview",
    custom_prompt: str = "",
    user_goals: dict = None,
    user_model_id: str = "demo_user"
) -> UserContext:
    """
    Agent 1: Context Agent
    Converts raw user intent, occasion selection, and goal sliders into structured targets.
    """
    defaults = {
        "job_interview": {"professional": 0.90, "approachable": 0.85, "confidence": 0.70, "creativity": 0.35, "minimal": 0.60},
        "wedding": {"professional": 0.50, "approachable": 0.90, "confidence": 0.75, "creativity": 0.70, "minimal": 0.50},
        "date": {"professional": 0.30, "approachable": 0.95, "confidence": 0.80, "creativity": 0.65, "minimal": 0.60},
        "presentation": {"professional": 0.92, "approachable": 0.75, "confidence": 0.90, "creativity": 0.50, "minimal": 0.70},
        "custom": {"professional": 0.80, "approachable": 0.80, "confidence": 0.70, "creativity": 0.50, "minimal": 0.60}
    }
    
    base_targets = defaults.get(occasion, defaults["job_interview"])
    if user_goals:
        for k, v in user_goals.items():
            if k in base_targets:
                base_targets[k] = float(v)
                
    return UserContext(
        occasion=occasion,
        occasion_label=occasion_label,
        occasion_description=custom_prompt or "Job Interview — Professional & Approachable",
        goals=GoalTargets(**base_targets),
        user_model_id=user_model_id,
        user_model_name="Demo User",
        user_photo_url="/static/models/model_sarah.png"
    )
