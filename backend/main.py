import os
import datetime
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from models import (
    UserContext, CatalogProduct, TryOnRequest,
    SimulationResult, CounterfactualResult
)
from catalog import PRODUCTS, get_product, list_all_products
from scoring_engine import calculate_deterministic_scores
from agents.context_agent import parse_user_intent
from agents.visual_decision_agent import evaluate_visual_decision
from agents.counterfactual_agent import run_counterfactual_simulation
from youcam_service import youcam_service
from storage import save_simulation, get_simulation, save_counterfactual

app = FastAPI(
    title="CounterLook API",
    description="Agentic Counterfactual Visual Simulation Engine powered by YouCam Virtual Try-On",
    version="1.0.0"
)

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure static directory exists and mount it
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
os.makedirs(STATIC_DIR, exist_ok=True)
os.makedirs(os.path.join(STATIC_DIR, "vto"), exist_ok=True)
os.makedirs(os.path.join(STATIC_DIR, "products"), exist_ok=True)
os.makedirs(os.path.join(STATIC_DIR, "models"), exist_ok=True)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/")
def read_root():
    return {
        "name": "CounterLook API",
        "status": "online",
        "description": "Agentic Counterfactual Visual Simulation Engine",
        "youcam_status": "active",
        "youcam_mode": "LIVE" if youcam_service.is_live else "DEMO_CACHED"
    }

@app.get("/api/products")
def get_products():
    """Returns the curated fashion catalog."""
    return list_all_products()

@app.get("/api/products/{product_id}")
def get_single_product(product_id: str):
    if product_id not in PRODUCTS:
        raise HTTPException(status_code=404, detail="Product not found")
    return get_product(product_id)

@app.post("/api/context")
def analyze_context(payload: dict):
    """
    Agent 1: Context Agent
    Translates user occasion, prompt, and goal priorities into structured targets.
    """
    occasion = payload.get("occasion", "job_interview")
    occasion_label = payload.get("occasion_label", "Job Interview")
    prompt = payload.get("prompt", "")
    goals = payload.get("goals", None)
    user_model_id = payload.get("user_model_id", "demo_user")
    
    context = parse_user_intent(
        occasion=occasion,
        occasion_label=occasion_label,
        custom_prompt=prompt,
        user_goals=goals,
        user_model_id=user_model_id
    )
    return context

@app.post("/api/simulate")
async def simulate_outfit(req: TryOnRequest):
    """
    Simulates baseline outfit with YouCam VTO, scores the visual output,
    and runs Agent 2 (Visual Decision Agent) to diagnose bottlenecks.
    """
    product = get_product(req.product_id)
    
    # Establish context
    if req.user_context:
        context = req.user_context
    else:
        context = parse_user_intent(user_model_id=req.user_model_id)
        
    # Execute YouCam Virtual Try-On
    vto_result = await youcam_service.generate_vto(
        user_photo_url=context.user_photo_url,
        garment_image_url=product.image_url,
        product_id=product.id
    )
    
    # Calculate deterministic compatibility scores
    total_score, breakdown = calculate_deterministic_scores(context, product)
    
    # Agent 2: Visual Decision Agent Diagnosis
    diagnosis = evaluate_visual_decision(context, product, breakdown, total_score)
    
    agent_stages = [
        {"id": "intent", "label": "Understanding Intent", "status": "completed", "detail": f"Decoded {context.occasion_label} profile."},
        {"id": "vto", "label": "Simulating Outfit", "status": "completed", "detail": f"Rendered via {vto_result.get('vto_engine')}."},
        {"id": "eval", "label": "Evaluating Visual Result", "status": "completed", "detail": f"Compatibility score computed: {total_score}/100."},
        {"id": "friction", "label": "Identifying Friction", "status": "completed", "detail": f"Primary issue: {diagnosis.primary_issue}"}
    ]
    
    sim_id = f"sim_{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}_{product.id[:10]}"
    
    sim = SimulationResult(
        id=sim_id,
        context=context,
        product=product,
        vto_image_url=vto_result.get("image_url", product.vto_render_url),
        total_score=total_score,
        breakdown=breakdown,
        diagnosis=diagnosis,
        agent_stages=agent_stages,
        created_at=datetime.datetime.now().isoformat(),
        is_counterfactual_available=True
    )
    
    save_simulation(sim)
    return sim

@app.post("/api/counterfactual")
async def execute_counterfactual(payload: dict):
    """
    Agent 3: Counterfactual Agent
    Executes the optimization loop:
    1. Hypothesizes solution to diagnosed friction.
    2. Searches catalog for 3 counterfactual candidates.
    3. Simulates candidate try-ons with YouCam VTO.
    4. Evaluates all candidates and selects the winning look (+21 pt gain).
    """
    product_id = payload.get("product_id", "prod_black_structured_blazer")
    baseline_score = payload.get("baseline_score", 68)
    
    # Get product and context
    product = get_product(product_id)
    raw_context = payload.get("context", {})
    if raw_context:
        context = UserContext(**raw_context)
    else:
        context = parse_user_intent()
        
    # Get diagnosis
    _, breakdown = calculate_deterministic_scores(context, product)
    diagnosis = evaluate_visual_decision(context, product, breakdown, baseline_score)
    
    # Run Agent 3 optimization loop
    cf_result = run_counterfactual_simulation(
        context=context,
        baseline_product=product,
        baseline_score=baseline_score,
        diagnosis=diagnosis
    )
    
    save_counterfactual(cf_result)
    return cf_result

@app.get("/api/simulation/{simulation_id}")
def fetch_simulation(simulation_id: str):
    sim = get_simulation(simulation_id)
    if not sim:
        raise HTTPException(status_code=404, detail="Simulation not found")
    return sim

@app.post("/api/orchestrate")
async def orchestrate_full_demo(payload: dict):
    """
    Full end-to-end orchestration endpoint for the complete demo flow.
    Runs context decoding, baseline VTO simulation, diagnosis, and counterfactual resolution.
    """
    product_id = payload.get("product_id", "prod_black_structured_blazer")
    occasion = payload.get("occasion", "job_interview")
    goals = payload.get("goals", None)
    
    context = parse_user_intent(occasion=occasion, user_goals=goals)
    product = get_product(product_id)
    
    # Baseline simulation
    baseline_vto = await youcam_service.generate_vto(
        user_photo_url=context.user_photo_url,
        garment_image_url=product.image_url,
        product_id=product.id
    )
    
    baseline_score, breakdown = calculate_deterministic_scores(context, product)
    diagnosis = evaluate_visual_decision(context, product, breakdown, baseline_score)
    
    # Counterfactual
    cf_result = run_counterfactual_simulation(
        context=context,
        baseline_product=product,
        baseline_score=baseline_score,
        diagnosis=diagnosis
    )
    
    return {
        "context": context,
        "product": product,
        "baseline_vto": baseline_vto,
        "baseline_score": baseline_score,
        "breakdown": breakdown,
        "diagnosis": diagnosis,
        "counterfactual": cf_result
    }
