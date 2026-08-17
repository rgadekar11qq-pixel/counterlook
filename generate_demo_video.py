import os
import math
import cv2
import numpy as np
from PIL import Image, ImageDraw

OUTPUT_DIR = os.path.dirname(__file__)
STATIC_DIR = os.path.join(OUTPUT_DIR, "backend", "static")
OUTPUT_VIDEO_PATH = os.path.join(OUTPUT_DIR, "counterlook_demo.mp4")

WIDTH, HEIGHT = 1920, 1080
FPS = 30

def create_gradient_canvas(top_rgb=(10, 11, 14), bot_rgb=(18, 20, 26)):
    base = Image.new("RGB", (WIDTH, HEIGHT), top_rgb)
    top_r, top_g, top_b = top_rgb
    bot_r, bot_g, bot_b = bot_rgb
    for y in range(HEIGHT):
        ratio = y / HEIGHT
        r = int(top_r + (bot_r - top_r) * ratio)
        g = int(top_g + (bot_g - top_g) * ratio)
        b = int(top_b + (bot_b - top_b) * ratio)
        line = Image.new("RGB", (WIDTH, 1), (r, g, b))
        base.paste(line, (0, y))
    return base

def pil_to_cv2(pil_img):
    return cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)

def draw_top_nav(draw, active_step=1):
    # Top navbar header
    draw.rectangle([0, 0, WIDTH, 70], fill=(12, 14, 18))
    draw.line([(0, 70), (WIDTH, 70)], fill=(255, 255, 255, 30), width=1)
    
    # Brand logo
    draw.rounded_rectangle([40, 16, 78, 54], radius=8, fill=(200, 168, 125))
    draw.text((52, 24), "C", fill=(10, 10, 10))
    draw.text((92, 22), "CounterLook", fill=(255, 255, 255))
    draw.text((92, 40), "Agentic Counterfactual Visual Simulation", fill=(160, 170, 185))
    
    # Steps
    steps = ["1. Intent & Garment", "2. Simulation Lab", "3. Proven Better"]
    for i, step in enumerate(steps):
        x = 750 + (i * 240)
        is_active = (i + 1 == active_step)
        bg = (200, 168, 125, 40) if is_active else (255, 255, 255, 10)
        text_color = (200, 168, 125) if is_active else (160, 170, 185)
        draw.rounded_rectangle([x, 18, x + 200, 52], radius=8, fill=bg, outline=(200, 168, 125, 100) if is_active else (255, 255, 255, 20))
        draw.text((x + 25, 28), step, fill=text_color)
        
    # Engine Pill
    draw.rounded_rectangle([WIDTH - 280, 18, WIDTH - 40, 52], radius=8, fill=(20, 30, 25), outline=(16, 185, 129, 100))
    draw.text((WIDTH - 260, 28), "YouCam Apparel VTO v2.4", fill=(110, 231, 183))

def build_scene_intro(frame_idx, total_frames):
    img = create_gradient_canvas((8, 9, 12), (18, 20, 26))
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Hero glowing aura
    draw.ellipse([WIDTH//2 - 400, HEIGHT//2 - 300, WIDTH//2 + 400, HEIGHT//2 + 300], fill=(200, 168, 125, 15))
    
    draw.rounded_rectangle([WIDTH//2 - 250, 180, WIDTH//2 + 250, 230], radius=25, fill=(200, 168, 125, 25), outline=(200, 168, 125, 80))
    draw.text((WIDTH//2 - 180, 198), "YOUCAM API HACKATHON 2026", fill=(200, 168, 125))
    
    draw.text((WIDTH//2 - 100, 280), "COUNTERLOOK", fill=(255, 255, 255))
    draw.text((WIDTH//2 - 220, 360), "Agentic Counterfactual Visual Simulation", fill=(200, 168, 125))
    
    # Value prop comparison cards
    draw.rounded_rectangle([WIDTH//2 - 620, 480, WIDTH//2 - 40, 720], radius=16, fill=(16, 18, 24, 220), outline=(255, 255, 255, 30))
    draw.text((WIDTH//2 - 580, 520), "CONVENTIONAL VTO", fill=(239, 68, 68))
    draw.text((WIDTH//2 - 580, 570), "\"Does this outfit look good?\"", fill=(240, 240, 245))
    draw.text((WIDTH//2 - 580, 620), "- Static visual render", fill=(160, 170, 185))
    draw.text((WIDTH//2 - 580, 650), "- No diagnosis of visual trade-offs", fill=(160, 170, 185))
    draw.text((WIDTH//2 - 580, 680), "- Cannot test counterfactuals", fill=(160, 170, 185))
    
    draw.rounded_rectangle([WIDTH//2 + 40, 480, WIDTH//2 + 620, 720], radius=16, fill=(16, 26, 22, 230), outline=(16, 185, 129, 100))
    draw.text((WIDTH//2 + 80, 520), "COUNTERLOOK (AGENTIC SIMULATION)", fill=(16, 185, 129))
    draw.text((WIDTH//2 + 80, 570), "\"What should I change before I buy?\"", fill=(255, 255, 255))
    draw.text((WIDTH//2 + 80, 620), "+ Understands user goal & occasion", fill=(180, 220, 200))
    draw.text((WIDTH//2 + 80, 650), "+ Diagnoses primary visual friction", fill=(180, 220, 200))
    draw.text((WIDTH//2 + 80, 680), "+ Tests counterfactuals & proves a better look", fill=(180, 220, 200))
    
    draw.text((WIDTH//2 - 280, 820), "DEMO SCENARIO: Senior Leadership Job Interview", fill=(200, 168, 125))
    draw.text((WIDTH//2 - 380, 860), "Goal: Professional (High) + Approachable (High) | Starting Look: Structured Black Blazer", fill=(160, 170, 185))
    
    return pil_to_cv2(img)

def build_scene_intent(frame_idx, total_frames):
    img = create_gradient_canvas()
    draw = ImageDraw.Draw(img, "RGBA")
    draw_top_nav(draw, active_step=1)
    
    # Hero Title
    draw.text((80, 100), "See the choice before you buy.", fill=(255, 255, 255))
    draw.text((80, 140), "Select your occasion, define what you want to project, and choose your starting look.", fill=(160, 170, 185))
    
    # Occasion selection card
    draw.rounded_rectangle([80, 200, 680, 580], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 25))
    draw.text((110, 230), "STEP 01: OCCASION", fill=(200, 168, 125))
    draw.text((110, 265), "What are you dressing for?", fill=(255, 255, 255))
    
    # Occasion cards (Interview selected)
    draw.rounded_rectangle([110, 310, 650, 390], radius=12, fill=(200, 168, 125, 40), outline=(200, 168, 125))
    draw.text((130, 330), "[X] Job Interview", fill=(255, 255, 255))
    draw.text((130, 355), "Executive interview and high-stakes meetings", fill=(200, 200, 210))
    
    draw.rounded_rectangle([110, 410, 650, 470], radius=12, fill=(255, 255, 255, 10), outline=(255, 255, 255, 20))
    draw.text((130, 430), "[ ] Keynote & Presentation", fill=(180, 180, 190))
    
    draw.rounded_rectangle([110, 490, 650, 550], radius=12, fill=(255, 255, 255, 10), outline=(255, 255, 255, 20))
    draw.text((130, 510), "[ ] Formal Wedding / Social", fill=(180, 180, 190))
    
    # Target Goals Card
    draw.rounded_rectangle([80, 610, 680, 980], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 25))
    draw.text((110, 635), "STEP 02: TARGET PROJECTION", fill=(200, 168, 125))
    
    # Professional Slider
    draw.text((110, 675), "Professionalism: 90% (Authority & Formality)", fill=(255, 255, 255))
    draw.rounded_rectangle([110, 705, 650, 720], radius=6, fill=(40, 45, 55))
    draw.rounded_rectangle([110, 705, 110 + int(540 * 0.90), 720], radius=6, fill=(200, 168, 125))
    
    # Approachable Slider
    draw.text((110, 745), "Approachability: 85% (Interpersonal Warmth)", fill=(255, 255, 255))
    draw.rounded_rectangle([110, 775, 650, 790], radius=6, fill=(40, 45, 55))
    draw.rounded_rectangle([110, 775, 110 + int(540 * 0.85), 790], radius=6, fill=(200, 168, 125))
    
    # Confidence Slider
    draw.text((110, 815), "Confidence: 70%", fill=(220, 220, 230))
    draw.rounded_rectangle([110, 845, 650, 855], radius=5, fill=(40, 45, 55))
    draw.rounded_rectangle([110, 845, 110 + int(540 * 0.70), 855], radius=5, fill=(160, 170, 185))
    
    draw.text((110, 885), "User Profile: Demo User (YouCam 4K Calibrated)", fill=(160, 170, 185))
    
    # Right: Starting Look Card
    draw.rounded_rectangle([720, 200, 1840, 980], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 25))
    draw.text((760, 235), "STARTING LOOK SELECTION", fill=(200, 168, 125))
    draw.text((760, 270), "Structured Black Peak-Lapel Blazer", fill=(255, 255, 255))
    draw.text((760, 305), "Atelier Vane | Heavy Wool Crepe with Padded Architectural Shoulders", fill=(160, 170, 185))
    
    # Embed Product Image if available
    prod_img_path = os.path.join(STATIC_DIR, "products", "prod_black_structured.png")
    if os.path.exists(prod_img_path):
        pimg = Image.open(prod_img_path).resize((460, 460))
        img.paste(pimg, (760, 350))
        
    draw.rounded_rectangle([1260, 350, 1800, 680], radius=12, fill=(12, 14, 18), outline=(255, 255, 255, 15))
    draw.text((1290, 380), "GARMENT SPECIFICATIONS", fill=(200, 168, 125))
    draw.text((1290, 420), "- Category: Blazer\n- Colorway: Onyx Black\n- Silhouette: Rigid Structured\n- Closure: Double-Breasted\n- Lapel: Sharp Peaked Lapels\n- Price: $395", fill=(220, 220, 235))
    
    draw.rounded_rectangle([760, 850, 1800, 930], radius=14, fill=(200, 168, 125), outline=(255, 255, 255, 150))
    draw.text((1180, 875), "SIMULATE MY LOOK ->", fill=(10, 10, 10))
    
    return pil_to_cv2(img)

def build_scene_lab_baseline(frame_idx, total_frames):
    img = create_gradient_canvas()
    draw = ImageDraw.Draw(img, "RGBA")
    draw_top_nav(draw, active_step=2)
    
    # Header
    draw.text((80, 95), "CounterLook Lab -- Baseline Try-On Simulation", fill=(255, 255, 255))
    
    # Left Spec Column
    draw.rounded_rectangle([80, 150, 520, 980], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 20))
    draw.text((110, 180), "INTENT VECTOR", fill=(200, 168, 125))
    draw.text((110, 215), "Occasion: Job Interview", fill=(255, 255, 255))
    draw.text((110, 245), "Target: Professional (90%) + Approachable (85%)", fill=(160, 170, 185))
    
    draw.line([(110, 285), (490, 285)], fill=(255, 255, 255, 20), width=1)
    
    draw.text((110, 310), "TESTED PRODUCT", fill=(200, 168, 125))
    draw.text((110, 345), "Structured Black Blazer", fill=(255, 255, 255))
    draw.text((110, 375), "Atelier Vane | $395", fill=(160, 170, 185))
    draw.text((110, 415), "Silhouette: Rigid Padded\nFabric: Heavy Wool Crepe", fill=(200, 200, 210))
    
    # Center: Large YouCam VTO Result
    draw.rounded_rectangle([550, 150, 1280, 980], radius=20, fill=(10, 11, 14), outline=(255, 255, 255, 30))
    draw.text((580, 175), "YOUCAM APPAREL VIRTUAL TRY-ON (BASELINE)", fill=(200, 168, 125))
    
    vto_img_path = os.path.join(STATIC_DIR, "vto", "vto_structured_black_68.png")
    if os.path.exists(vto_img_path):
        vimg = Image.open(vto_img_path).resize((620, 750))
        img.paste(vimg, (600, 210))
        
    # Right: Decision Engine & Score
    draw.rounded_rectangle([1310, 150, 1840, 980], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 20))
    draw.text((1340, 180), "VISUAL DECISION SCORE", fill=(200, 168, 125))
    
    # Score Dial 68
    draw.rounded_rectangle([1340, 220, 1810, 330], radius=14, fill=(12, 14, 18), outline=(239, 68, 68, 120))
    draw.text((1370, 240), "68 / 100", fill=(239, 68, 68))
    draw.text((1370, 290), "Sub-optimal: High authority but severe rigidity trade-off", fill=(200, 170, 170))
    
    # Dimensions
    draw.text((1340, 360), "Professional Alignment: 91 / 100", fill=(255, 255, 255))
    draw.text((1340, 395), "Approachable Alignment: 62 / 100 (23 pt deficit)", fill=(239, 68, 68))
    draw.text((1340, 430), "Visual Coherence: 73 / 100", fill=(200, 200, 210))
    
    # Primary Friction Box
    draw.rounded_rectangle([1340, 480, 1810, 720], radius=14, fill=(28, 16, 20), outline=(239, 68, 68, 150))
    draw.text((1360, 505), "PRIMARY ISSUE DIAGNOSED (AGENT 2)", fill=(252, 165, 165))
    draw.text((1360, 545), "\"Silhouette is highly structured.\nThis strengthens authority but\nreduces approachability.\"", fill=(255, 255, 255))
    draw.text((1360, 640), "[!] Padded square shoulders create visual distance\n[V] Formal black colorway aligns with standards", fill=(200, 180, 180))
    
    # CTA: Run Counterfactual
    draw.rounded_rectangle([1340, 860, 1810, 940], radius=14, fill=(200, 168, 125), outline=(255, 255, 255, 120))
    draw.text((1460, 885), "RUN COUNTERFACTUAL ->", fill=(10, 10, 10))
    
    return pil_to_cv2(img)

def build_scene_counterfactual(frame_idx, total_frames):
    img = create_gradient_canvas()
    draw = ImageDraw.Draw(img, "RGBA")
    draw_top_nav(draw, active_step=2)
    
    draw.text((80, 95), "Counterfactual Optimization Loop -- Testing 3 Alternatives", fill=(255, 255, 255))
    
    # Agent hypothesis banner
    draw.rounded_rectangle([80, 140, 1840, 230], radius=14, fill=(16, 26, 22), outline=(16, 185, 129, 120))
    draw.text((110, 160), "AGENT 3 HYPOTHESIS & OPTIMIZATION PLAN:", fill=(16, 185, 129))
    draw.text((110, 190), "\"Preserve formal executive palette and interview suitability while softening architectural shoulder rigidity.\"", fill=(255, 255, 255))
    
    # 3 Candidates Grid
    # Candidate A
    draw.rounded_rectangle([80, 260, 620, 840], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 20))
    draw.text((110, 285), "ALTERNATIVE A (NAVY UNSTRUCTURED)", fill=(160, 170, 185))
    draw.text((110, 315), "Score: 73 / 100  (+5)", fill=(255, 255, 255))
    draw.text((110, 350), "Key Change: Washed wool + midnight navy\nOutcome: High warmth, but loses 13 pts formality.", fill=(160, 170, 185))
    img_a_path = os.path.join(STATIC_DIR, "vto", "vto_navy_relaxed_73.png")
    if os.path.exists(img_a_path):
        img.paste(Image.open(img_a_path).resize((480, 420)), (110, 400))
        
    # Candidate B (WINNER)
    draw.rounded_rectangle([660, 240, 1260, 860], radius=18, fill=(14, 28, 22), outline=(16, 185, 129), width=3)
    draw.rounded_rectangle([680, 255, 960, 285], radius=6, fill=(16, 185, 129))
    draw.text((700, 262), "OPTIMAL ALTERNATIVE B (WINNER)", fill=(10, 10, 10))
    draw.text((690, 305), "Soft-Tailored Fluid Black Blazer", fill=(255, 255, 255))
    draw.text((690, 340), "Score: 89 / 100  (+21 IMPROVEMENT)", fill=(16, 185, 129))
    draw.text((690, 370), "Natural shoulder drape preserves formal authority while surging approachability to 86.", fill=(180, 220, 200))
    img_b_path = os.path.join(STATIC_DIR, "vto", "vto_soft_black_89.png")
    if os.path.exists(img_b_path):
        img.paste(Image.open(img_b_path).resize((520, 440)), (700, 405))
        
    # Candidate C
    draw.rounded_rectangle([1300, 260, 1840, 840], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 20))
    draw.text((1330, 285), "ALTERNATIVE C (CHARCOAL MINIMAL)", fill=(160, 170, 185))
    draw.text((1330, 315), "Score: 79 / 100  (+11)", fill=(255, 255, 255))
    draw.text((1330, 350), "Key Change: Single button concealed worsted twill\nOutcome: Solid balance, but muted presence.", fill=(160, 170, 185))
    img_c_path = os.path.join(STATIC_DIR, "vto", "vto_charcoal_minimal_79.png")
    if os.path.exists(img_c_path):
        img.paste(Image.open(img_c_path).resize((480, 420)), (1330, 400))
        
    # Bottom Bar: Animate 68 -> 89 (+21 Improvement)
    draw.rounded_rectangle([80, 890, 1840, 990], radius=14, fill=(12, 14, 18), outline=(16, 185, 129, 100))
    draw.text((120, 925), "SIMULATION RESULT: 68 -> 89  (+21 GAIN)", fill=(16, 185, 129))
    draw.text((1400, 925), "VIEW FINAL PROOF & DECISION ->", fill=(200, 168, 125))
    
    return pil_to_cv2(img)

def build_scene_proof(frame_idx, total_frames):
    img = create_gradient_canvas()
    draw = ImageDraw.Draw(img, "RGBA")
    draw_top_nav(draw, active_step=3)
    
    # Proof Header
    draw.text((80, 95), "PROVEN BETTER -- Side-by-Side Visual Decision Proof", fill=(255, 255, 255))
    
    # Left Original
    draw.rounded_rectangle([80, 150, 780, 850], radius=18, fill=(18, 20, 26), outline=(255, 255, 255, 20))
    draw.text((110, 175), "ORIGINAL LOOK (BASELINE)", fill=(239, 68, 68))
    draw.text((110, 205), "Structured Black Blazer | Score: 68 / 100", fill=(255, 255, 255))
    vto_orig = os.path.join(STATIC_DIR, "vto", "vto_structured_black_68.png")
    if os.path.exists(vto_orig):
        img.paste(Image.open(vto_orig).resize((520, 580)), (120, 240))
        
    # Center Gain Badge
    draw.rounded_rectangle([820, 420, 980, 580], radius=16, fill=(16, 185, 129), outline=(255, 255, 255))
    draw.text((870, 460), "GAIN", fill=(10, 10, 10))
    draw.text((860, 500), "+21", fill=(10, 10, 10))
    
    # Right Recommended
    draw.rounded_rectangle([1020, 150, 1840, 850], radius=18, fill=(14, 28, 22), outline=(16, 185, 129), width=2)
    draw.text((1050, 175), "COUNTERLOOK RECOMMENDATION (PROVEN)", fill=(16, 185, 129))
    draw.text((1050, 205), "Soft-Tailored Fluid Black Blazer | Score: 89 / 100", fill=(255, 255, 255))
    vto_rec = os.path.join(STATIC_DIR, "vto", "vto_soft_black_89.png")
    if os.path.exists(vto_rec):
        img.paste(Image.open(vto_rec).resize((520, 580)), (1060, 240))
        
    # Bottom Changed vs Preserved Audit
    draw.rounded_rectangle([80, 870, 940, 1020], radius=12, fill=(18, 20, 26), outline=(255, 255, 255, 15))
    draw.text((100, 885), "CHANGED:", fill=(200, 168, 125))
    draw.text((100, 915), "- Shoulder construction: Padded box -> Natural soft drape\n- Lapel curvature: Severe peak -> Fluid gentle notch\n- Approachability score: 62 -> 86 (+24 pts)", fill=(220, 220, 230))
    
    draw.rounded_rectangle([980, 870, 1840, 1020], radius=12, fill=(14, 26, 20), outline=(16, 185, 129, 80))
    draw.text((1000, 885), "PRESERVED:", fill=(16, 185, 129))
    draw.text((1000, 915), "- Executive Onyx Black colorway & interview suitability\n- Formal authority signal (90 Professionalism retained)\n- Clean minimalist lines & professional gravitas", fill=(200, 230, 215))
    
    return pil_to_cv2(img)

def generate_video():
    print(f"Rendering CounterLook Demo Video -> {OUTPUT_VIDEO_PATH}")
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(OUTPUT_VIDEO_PATH, fourcc, FPS, (WIDTH, HEIGHT))
    
    scenes = [
        (build_scene_intro, 150, "Scene 1: Pitch & Value Proposition"),
        (build_scene_intent, 180, "Scene 2: Intent & Occasion Setup"),
        (build_scene_lab_baseline, 210, "Scene 3: Baseline VTO & Diagnosis"),
        (build_scene_counterfactual, 240, "Scene 4: Counterfactual Alternatives"),
        (build_scene_proof, 240, "Scene 5: Proven Better Side-by-Side")
    ]
    
    total_frames = sum(s[1] for s in scenes)
    
    for scene_func, count, name in scenes:
        print(f"Generating {name} ({count} frames)...")
        for i in range(count):
            frame = scene_func(i, count)
            out.write(frame)
            
    out.release()
    print(f"[SUCCESS] Demo video generated successfully! Total frames: {total_frames} ({total_frames//FPS}s)")
    print(f"Video file saved at: {OUTPUT_VIDEO_PATH}")

if __name__ == "__main__":
    generate_video()
