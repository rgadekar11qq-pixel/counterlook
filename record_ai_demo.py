import os
import sys
import math
import asyncio
import cv2
import numpy as np
import imageio_ffmpeg
import subprocess
import edge_tts
from PIL import Image, ImageDraw

OUTPUT_DIR = os.path.dirname(__file__)
STATIC_DIR = os.path.join(OUTPUT_DIR, "backend", "static")
AUDIO_DIR = os.path.join(OUTPUT_DIR, "temp_audio")
TEMP_VIDEO_PATH = os.path.join(OUTPUT_DIR, "temp_visuals.mp4")
FINAL_OUTPUT_PATH = os.path.join(OUTPUT_DIR, "counterlook_demo.mp4")

os.makedirs(AUDIO_DIR, exist_ok=True)

WIDTH, HEIGHT = 1920, 1080
FPS = 30
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()

VOICE = "en-US-JennyNeural"  # Professional, crisp, neutral-warm studio tone

SCRIPT_SEGMENTS = [
    {
        "id": "scene_1_intro",
        "text": "Most virtual try-on tools ask a single superficial question: Does this outfit look good? But CounterLook asks the real question: What should I change before I buy? CounterLook is an agentic counterfactual visual simulation and decision engine, powered by YouCam Apparel Virtual Try-On.",
        "type": "intro"
    },
    {
        "id": "scene_2_intent",
        "text": "Let's take a high-stakes scenario: preparing for an executive job interview. Our user wants to project authority and professionalism, but also interpersonal approachability. We define our target goals and select our starting look: a structured black peak-lapel blazer.",
        "type": "intent"
    },
    {
        "id": "scene_3_baseline",
        "text": "We click Simulate My Look. YouCam Apparel Virtual Try-On renders the garment on the user, and our Decision Agent evaluates the visual output. The baseline Visual Decision Score is 68 out of 100. The AI identifies the friction immediately: while professionalism is high at 91, approachability drops to 62. The rigid padded shoulder silhouette acts as an interpersonal barrier.",
        "type": "baseline"
    },
    {
        "id": "scene_4_counterfactual",
        "text": "Now we run CounterLook's core engine: Run Counterfactual. The agent formulates a precise hypothesis: Preserve formal authority while reducing silhouette rigidity. It searches the catalog and evaluates three candidate cuts through parallel YouCam try-on passes. Candidate B, a soft-tailored fluid wool blazer, wins with a score of 89 out of 100, achieving a plus 21 point improvement!",
        "type": "counterfactual"
    },
    {
        "id": "scene_5_proof",
        "text": "On our final decision screen, the proof is side-by-side. The formal black palette and interview suitability are preserved 100 percent, while softening the shoulder silhouette surges approachability by plus 24 points. CounterLook doesn't just recommend a product. It runs a visual counterfactual, changes the weak point, and proves the better choice.",
        "type": "proof"
    }
]

async def generate_voiceovers():
    print(f"Generating AI Voiceover using {VOICE}...")
    audio_files = []
    
    for seg in SCRIPT_SEGMENTS:
        mp3_path = os.path.join(AUDIO_DIR, f"{seg['id']}.mp3")
        wav_path = os.path.join(AUDIO_DIR, f"{seg['id']}.wav")
        
        communicate = edge_tts.Communicate(seg["text"], VOICE, rate="-2%")
        await communicate.save(mp3_path)
        
        # Convert MP3 to WAV to get exact duration
        cmd = [FFMPEG_EXE, "-y", "-i", mp3_path, "-ar", "44100", "-ac", "2", wav_path]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # Get duration using ffprobe/ffmpeg info
        probe_cmd = [FFMPEG_EXE, "-i", wav_path]
        proc = subprocess.run(probe_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        # Extract duration from ffmpeg stderr
        duration = 8.0 # default fallback
        for line in proc.stderr.splitlines():
            if "Duration:" in line:
                try:
                    time_str = line.split("Duration:")[1].split(",")[0].strip()
                    parts = time_str.split(":")
                    duration = float(parts[0]) * 3600 + float(parts[1]) * 60 + float(parts[2])
                except Exception:
                    pass
                break
                
        # Add 0.5s padding for visual pacing
        duration += 0.6
        seg["duration"] = duration
        seg["wav_path"] = wav_path
        seg["frames"] = int(duration * FPS)
        print(f"  Generated {seg['id']}: duration={duration:.2f}s ({seg['frames']} frames)")
        audio_files.append(wav_path)
        
    # Combine all wav files into single master audio track
    concat_list_path = os.path.join(AUDIO_DIR, "concat_list.txt")
    master_audio_path = os.path.join(AUDIO_DIR, "master_narration.wav")
    
    with open(concat_list_path, "w", encoding="utf-8") as f:
        for p in audio_files:
            f.write(f"file '{os.path.abspath(p).replace(chr(92), '/')}'\n")
            
    concat_cmd = [FFMPEG_EXE, "-y", "-f", "concat", "-safe", "0", "-i", concat_list_path, "-c", "copy", master_audio_path]
    subprocess.run(concat_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"Master audio track compiled -> {master_audio_path}")
    return master_audio_path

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
    draw.rectangle([0, 0, WIDTH, 70], fill=(12, 14, 18))
    draw.line([(0, 70), (WIDTH, 70)], fill=(255, 255, 255, 30), width=1)
    
    draw.rounded_rectangle([40, 16, 78, 54], radius=8, fill=(200, 168, 125))
    draw.text((52, 24), "C", fill=(10, 10, 10))
    draw.text((92, 22), "CounterLook", fill=(255, 255, 255))
    draw.text((92, 40), "Agentic Counterfactual Visual Simulation", fill=(160, 170, 185))
    
    steps = ["1. Intent & Garment", "2. Simulation Lab", "3. Proven Better"]
    for i, step in enumerate(steps):
        x = 750 + (i * 240)
        is_active = (i + 1 == active_step)
        bg = (200, 168, 125, 40) if is_active else (255, 255, 255, 10)
        text_color = (200, 168, 125) if is_active else (160, 170, 185)
        draw.rounded_rectangle([x, 18, x + 200, 52], radius=8, fill=bg, outline=(200, 168, 125, 100) if is_active else (255, 255, 255, 20))
        draw.text((x + 25, 28), step, fill=text_color)
        
    draw.rounded_rectangle([WIDTH - 280, 18, WIDTH - 40, 52], radius=8, fill=(20, 30, 25), outline=(16, 185, 129, 100))
    draw.text((WIDTH - 260, 28), "YouCam Apparel VTO v2.4", fill=(110, 231, 183))

def build_scene_intro(frame_idx, total_frames):
    img = create_gradient_canvas((8, 9, 12), (18, 20, 26))
    draw = ImageDraw.Draw(img, "RGBA")
    
    draw.ellipse([WIDTH//2 - 400, HEIGHT//2 - 300, WIDTH//2 + 400, HEIGHT//2 + 300], fill=(200, 168, 125, 15))
    draw.rounded_rectangle([WIDTH//2 - 250, 180, WIDTH//2 + 250, 230], radius=25, fill=(200, 168, 125, 25), outline=(200, 168, 125, 80))
    draw.text((WIDTH//2 - 180, 198), "YOUCAM API HACKATHON 2026", fill=(200, 168, 125))
    
    draw.text((WIDTH//2 - 100, 280), "COUNTERLOOK", fill=(255, 255, 255))
    draw.text((WIDTH//2 - 220, 360), "Agentic Counterfactual Visual Simulation", fill=(200, 168, 125))
    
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
    
    # Bottom AI Voiceover Subtitle Caption
    draw.rounded_rectangle([200, 940, WIDTH - 200, 1020], radius=12, fill=(10, 12, 16, 240), outline=(200, 168, 125, 80))
    draw.text((230, 965), "[AI Narration]: \"CounterLook is an agentic visual simulation engine powered by YouCam VTO.\"", fill=(240, 240, 250))
    
    return pil_to_cv2(img)

def build_scene_intent(frame_idx, total_frames):
    img = create_gradient_canvas()
    draw = ImageDraw.Draw(img, "RGBA")
    draw_top_nav(draw, active_step=1)
    
    draw.text((80, 100), "See the choice before you buy.", fill=(255, 255, 255))
    draw.text((80, 140), "Select your occasion, define what you want to project, and choose your starting look.", fill=(160, 170, 185))
    
    draw.rounded_rectangle([80, 200, 680, 580], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 25))
    draw.text((110, 230), "STEP 01: OCCASION", fill=(200, 168, 125))
    draw.text((110, 265), "What are you dressing for?", fill=(255, 255, 255))
    
    draw.rounded_rectangle([110, 310, 650, 390], radius=12, fill=(200, 168, 125, 40), outline=(200, 168, 125))
    draw.text((130, 330), "[X] Job Interview", fill=(255, 255, 255))
    draw.text((130, 355), "Executive interview and high-stakes meetings", fill=(200, 200, 210))
    
    draw.rounded_rectangle([110, 410, 650, 470], radius=12, fill=(255, 255, 255, 10), outline=(255, 255, 255, 20))
    draw.text((130, 430), "[ ] Keynote & Presentation", fill=(180, 180, 190))
    
    draw.rounded_rectangle([110, 490, 650, 550], radius=12, fill=(255, 255, 255, 10), outline=(255, 255, 255, 20))
    draw.text((130, 510), "[ ] Formal Wedding / Social", fill=(180, 180, 190))
    
    draw.rounded_rectangle([80, 610, 680, 930], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 25))
    draw.text((110, 635), "STEP 02: TARGET PROJECTION", fill=(200, 168, 125))
    
    draw.text((110, 675), "Professionalism: 90% (Authority & Formality)", fill=(255, 255, 255))
    draw.rounded_rectangle([110, 705, 650, 720], radius=6, fill=(40, 45, 55))
    draw.rounded_rectangle([110, 705, 110 + int(540 * 0.90), 720], radius=6, fill=(200, 168, 125))
    
    draw.text((110, 745), "Approachability: 85% (Interpersonal Warmth)", fill=(255, 255, 255))
    draw.rounded_rectangle([110, 775, 650, 790], radius=6, fill=(40, 45, 55))
    draw.rounded_rectangle([110, 775, 110 + int(540 * 0.85), 790], radius=6, fill=(200, 168, 125))
    
    draw.text((110, 815), "Confidence: 70%", fill=(220, 220, 230))
    draw.rounded_rectangle([110, 845, 650, 855], radius=5, fill=(40, 45, 55))
    draw.rounded_rectangle([110, 845, 110 + int(540 * 0.70), 855], radius=5, fill=(160, 170, 185))
    
    draw.text((110, 880), "User Profile: Demo User (YouCam Calibrated)", fill=(160, 170, 185))
    
    draw.rounded_rectangle([720, 200, 1840, 930], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 25))
    draw.text((760, 235), "STARTING LOOK SELECTION", fill=(200, 168, 125))
    draw.text((760, 270), "Structured Black Peak-Lapel Blazer", fill=(255, 255, 255))
    draw.text((760, 305), "Vane Studio | Heavy Wool Blend with Padded Architectural Shoulders", fill=(160, 170, 185))
    
    prod_img_path = os.path.join(STATIC_DIR, "products", "prod_black_structured.png")
    if os.path.exists(prod_img_path):
        pimg = Image.open(prod_img_path).resize((440, 440))
        img.paste(pimg, (760, 350))
        
    draw.rounded_rectangle([1240, 350, 1800, 680], radius=12, fill=(12, 14, 18), outline=(255, 255, 255, 15))
    draw.text((1270, 380), "GARMENT SPECIFICATIONS", fill=(200, 168, 125))
    draw.text((1270, 420), "- Category: Blazer\n- Colorway: Onyx Black\n- Silhouette: Rigid Structured\n- Closure: Double-Breasted\n- Lapel: Peaked Lapels\n- Price: $395", fill=(220, 220, 235))
    
    draw.rounded_rectangle([760, 820, 1800, 900], radius=14, fill=(200, 168, 125), outline=(255, 255, 255, 150))
    draw.text((1180, 845), "SIMULATE MY LOOK ->", fill=(10, 10, 10))
    
    # Subtitle Caption
    draw.rounded_rectangle([200, 960, WIDTH - 200, 1040], radius=12, fill=(10, 12, 16, 240), outline=(200, 168, 125, 80))
    draw.text((230, 985), "[AI Narration]: \"Our user wants to project authority (90%) and approachability (85%) for a Job Interview.\"", fill=(240, 240, 250))
    
    return pil_to_cv2(img)

def build_scene_lab_baseline(frame_idx, total_frames):
    img = create_gradient_canvas()
    draw = ImageDraw.Draw(img, "RGBA")
    draw_top_nav(draw, active_step=2)
    
    draw.text((80, 95), "CounterLook Lab -- Baseline Try-On Simulation", fill=(255, 255, 255))
    
    draw.rounded_rectangle([80, 150, 520, 930], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 20))
    draw.text((110, 180), "INTENT VECTOR", fill=(200, 168, 125))
    draw.text((110, 215), "Occasion: Job Interview", fill=(255, 255, 255))
    draw.text((110, 245), "Target: Professional (90%) + Approachable (85%)", fill=(160, 170, 185))
    
    draw.line([(110, 285), (490, 285)], fill=(255, 255, 255, 20), width=1)
    
    draw.text((110, 310), "TESTED PRODUCT", fill=(200, 168, 125))
    draw.text((110, 345), "Structured Black Blazer", fill=(255, 255, 255))
    draw.text((110, 375), "Vane Studio | $395", fill=(160, 170, 185))
    draw.text((110, 415), "Silhouette: Rigid Padded\nFabric: Heavy Wool Blend", fill=(200, 200, 210))
    
    draw.rounded_rectangle([550, 150, 1280, 930], radius=20, fill=(10, 11, 14), outline=(255, 255, 255, 30))
    draw.text((580, 175), "YOUCAM APPAREL VIRTUAL TRY-ON (BASELINE)", fill=(200, 168, 125))
    
    vto_img_path = os.path.join(STATIC_DIR, "vto", "vto_structured_black_68.png")
    if os.path.exists(vto_img_path):
        vimg = Image.open(vto_img_path).resize((620, 710))
        img.paste(vimg, (600, 210))
        
    draw.rounded_rectangle([1310, 150, 1840, 930], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 20))
    draw.text((1340, 180), "VISUAL DECISION SCORE", fill=(200, 168, 125))
    
    draw.rounded_rectangle([1340, 220, 1810, 330], radius=14, fill=(12, 14, 18), outline=(239, 68, 68, 120))
    draw.text((1370, 240), "68 / 100", fill=(239, 68, 68))
    draw.text((1370, 290), "Sub-optimal: High authority but severe rigidity trade-off", fill=(200, 170, 170))
    
    draw.text((1340, 360), "Professional Alignment: 91 / 100", fill=(255, 255, 255))
    draw.text((1340, 395), "Approachable Alignment: 62 / 100 (23 pt deficit)", fill=(239, 68, 68))
    draw.text((1340, 430), "Visual Coherence: 73 / 100", fill=(200, 200, 210))
    
    draw.rounded_rectangle([1340, 480, 1810, 710], radius=14, fill=(28, 16, 20), outline=(239, 68, 68, 150))
    draw.text((1360, 505), "PRIMARY ISSUE DIAGNOSED (AGENT 2)", fill=(252, 165, 165))
    draw.text((1360, 545), "\"Silhouette is highly structured.\nThis strengthens authority but\nreduces approachability.\"", fill=(255, 255, 255))
    draw.text((1360, 635), "[!] Padded square shoulders create visual distance\n[V] Formal black colorway aligns with standards", fill=(200, 180, 180))
    
    draw.rounded_rectangle([1340, 830, 1810, 910], radius=14, fill=(200, 168, 125), outline=(255, 255, 255, 120))
    draw.text((1460, 855), "RUN COUNTERFACTUAL ->", fill=(10, 10, 10))
    
    # Subtitle Caption
    draw.rounded_rectangle([200, 960, WIDTH - 200, 1040], radius=12, fill=(10, 12, 16, 240), outline=(200, 168, 125, 80))
    draw.text((230, 985), "[AI Narration]: \"Baseline score is 68. The rigid padded shoulder silhouette acts as an interpersonal barrier.\"", fill=(240, 240, 250))
    
    return pil_to_cv2(img)

def build_scene_counterfactual(frame_idx, total_frames):
    img = create_gradient_canvas()
    draw = ImageDraw.Draw(img, "RGBA")
    draw_top_nav(draw, active_step=2)
    
    draw.text((80, 95), "Counterfactual Optimization Loop -- Testing 3 Alternatives", fill=(255, 255, 255))
    
    draw.rounded_rectangle([80, 140, 1840, 220], radius=14, fill=(16, 26, 22), outline=(16, 185, 129, 120))
    draw.text((110, 158), "AGENT 3 HYPOTHESIS & OPTIMIZATION PLAN:", fill=(16, 185, 129))
    draw.text((110, 185), "\"Preserve formal executive palette and interview suitability while softening architectural shoulder rigidity.\"", fill=(255, 255, 255))
    
    # Candidate A
    draw.rounded_rectangle([80, 240, 620, 810], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 20))
    draw.text((110, 260), "ALTERNATIVE A (NAVY UNSTRUCTURED)", fill=(160, 170, 185))
    draw.text((110, 285), "Score: 73 / 100  (+5)", fill=(255, 255, 255))
    draw.text((110, 315), "Key Change: Washed wool + midnight navy\nOutcome: High warmth, but loses 13 pts formality.", fill=(160, 170, 185))
    img_a_path = os.path.join(STATIC_DIR, "vto", "vto_navy_relaxed_73.png")
    if os.path.exists(img_a_path):
        img.paste(Image.open(img_a_path).resize((480, 420)), (110, 370))
        
    # Candidate B (WINNER)
    draw.rounded_rectangle([660, 230, 1260, 830], radius=18, fill=(14, 28, 22), outline=(16, 185, 129), width=3)
    draw.rounded_rectangle([680, 245, 960, 275], radius=6, fill=(16, 185, 129))
    draw.text((700, 252), "OPTIMAL ALTERNATIVE B (WINNER)", fill=(10, 10, 10))
    draw.text((690, 290), "Soft-Tailored Fluid Black Blazer", fill=(255, 255, 255))
    draw.text((690, 320), "Score: 89 / 100  (+21 IMPROVEMENT)", fill=(16, 185, 129))
    draw.text((690, 345), "Natural shoulder drape preserves formal authority while surging approachability to 86.", fill=(180, 220, 200))
    img_b_path = os.path.join(STATIC_DIR, "vto", "vto_soft_black_89.png")
    if os.path.exists(img_b_path):
        img.paste(Image.open(img_b_path).resize((520, 430)), (700, 385))
        
    # Candidate C
    draw.rounded_rectangle([1300, 240, 1840, 810], radius=16, fill=(18, 20, 26), outline=(255, 255, 255, 20))
    draw.text((1330, 260), "ALTERNATIVE C (CHARCOAL MINIMAL)", fill=(160, 170, 185))
    draw.text((1330, 285), "Score: 79 / 100  (+11)", fill=(255, 255, 255))
    draw.text((1330, 315), "Key Change: Single button charcoal wool twill\nOutcome: Solid balance, but muted presence.", fill=(160, 170, 185))
    img_c_path = os.path.join(STATIC_DIR, "vto", "vto_charcoal_minimal_79.png")
    if os.path.exists(img_c_path):
        img.paste(Image.open(img_c_path).resize((480, 420)), (1330, 370))
        
    draw.rounded_rectangle([80, 850, 1840, 930], radius=14, fill=(12, 14, 18), outline=(16, 185, 129, 100))
    draw.text((120, 875), "SIMULATION RESULT: 68 -> 89  (+21 GAIN)", fill=(16, 185, 129))
    draw.text((1400, 875), "VIEW FINAL PROOF & DECISION ->", fill=(200, 168, 125))
    
    # Subtitle Caption
    draw.rounded_rectangle([200, 960, WIDTH - 200, 1040], radius=12, fill=(10, 12, 16, 240), outline=(200, 168, 125, 80))
    draw.text((230, 985), "[AI Narration]: \"Candidate B -- the Soft-Tailored Fluid Blazer -- wins with 89/100, achieving a +21 point gain!\"", fill=(240, 240, 250))
    
    return pil_to_cv2(img)

def build_scene_proof(frame_idx, total_frames):
    img = create_gradient_canvas()
    draw = ImageDraw.Draw(img, "RGBA")
    draw_top_nav(draw, active_step=3)
    
    draw.text((80, 95), "PROVEN BETTER -- Side-by-Side Visual Decision Proof", fill=(255, 255, 255))
    
    draw.rounded_rectangle([80, 150, 780, 800], radius=18, fill=(18, 20, 26), outline=(255, 255, 255, 20))
    draw.text((110, 170), "ORIGINAL LOOK (BASELINE)", fill=(239, 68, 68))
    draw.text((110, 195), "Structured Black Blazer | Score: 68 / 100", fill=(255, 255, 255))
    vto_orig = os.path.join(STATIC_DIR, "vto", "vto_structured_black_68.png")
    if os.path.exists(vto_orig):
        img.paste(Image.open(vto_orig).resize((520, 540)), (120, 230))
        
    draw.rounded_rectangle([820, 390, 980, 550], radius=16, fill=(16, 185, 129), outline=(255, 255, 255))
    draw.text((870, 430), "GAIN", fill=(10, 10, 10))
    draw.text((860, 470), "+21", fill=(10, 10, 10))
    
    draw.rounded_rectangle([1020, 150, 1840, 800], radius=18, fill=(14, 28, 22), outline=(16, 185, 129), width=2)
    draw.text((1050, 170), "COUNTERLOOK RECOMMENDATION (PROVEN)", fill=(16, 185, 129))
    draw.text((1050, 195), "Soft-Tailored Fluid Black Blazer | Score: 89 / 100", fill=(255, 255, 255))
    vto_rec = os.path.join(STATIC_DIR, "vto", "vto_soft_black_89.png")
    if os.path.exists(vto_rec):
        img.paste(Image.open(vto_rec).resize((520, 540)), (1060, 230))
        
    draw.rounded_rectangle([80, 820, 940, 940], radius=12, fill=(18, 20, 26), outline=(255, 255, 255, 15))
    draw.text((100, 835), "CHANGED:", fill=(200, 168, 125))
    draw.text((100, 860), "- Shoulder construction: Padded box -> Natural soft drape\n- Lapel curvature: Severe peak -> Fluid gentle notch\n- Approachability score: 62 -> 86 (+24 pts)", fill=(220, 220, 230))
    
    draw.rounded_rectangle([980, 820, 1840, 940], radius=12, fill=(14, 26, 20), outline=(16, 185, 129, 80))
    draw.text((1000, 835), "PRESERVED:", fill=(16, 185, 129))
    draw.text((1000, 860), "- Executive Onyx Black colorway & interview suitability\n- Formal authority signal (90 Professionalism retained)\n- Clean minimalist lines & professional gravitas", fill=(200, 230, 215))
    
    # Subtitle Caption
    draw.rounded_rectangle([200, 960, WIDTH - 200, 1040], radius=12, fill=(10, 12, 16, 240), outline=(200, 168, 125, 80))
    draw.text((230, 985), "[AI Narration]: \"CounterLook doesn't just recommend a look. It tests alternatives, changes the weak point, and proves the better choice.\"", fill=(240, 240, 250))
    
    return pil_to_cv2(img)

async def main():
    # 1. Generate Voiceover Audio Track
    master_audio = await generate_voiceovers()
    
    # 2. Render Video Frames matched to Audio Timings
    print("Rendering Visual Video Frames...")
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(TEMP_VIDEO_PATH, fourcc, FPS, (WIDTH, HEIGHT))
    
    scene_map = {
        "intro": build_scene_intro,
        "intent": build_scene_intent,
        "baseline": build_scene_lab_baseline,
        "counterfactual": build_scene_counterfactual,
        "proof": build_scene_proof
    }
    
    total_rendered_frames = 0
    for seg in SCRIPT_SEGMENTS:
        builder = scene_map[seg["type"]]
        num_frames = seg["frames"]
        print(f"  Rendering {seg['id']} ({num_frames} frames)...")
        for f in range(num_frames):
            frame = builder(f, num_frames)
            out.write(frame)
            total_rendered_frames += 1
            
    out.release()
    print(f"Visual stream rendered -> {TEMP_VIDEO_PATH} ({total_rendered_frames} frames, {total_rendered_frames/FPS:.2f}s)")
    
    # 3. Mux Visuals + Audio into final MP4 with AAC Audio
    print("Muxing AI Voiceover and Visuals into final MP4...")
    mux_cmd = [
        FFMPEG_EXE, "-y",
        "-i", TEMP_VIDEO_PATH,
        "-i", master_audio,
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        FINAL_OUTPUT_PATH
    ]
    subprocess.run(mux_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    # Cleanup temp files
    if os.path.exists(TEMP_VIDEO_PATH):
        try: os.remove(TEMP_VIDEO_PATH)
        except Exception: pass
        
    print(f"\n[SUCCESS] Master Hackathon Demo Video with AI Voiceover successfully saved!")
    print(f"Final Video File: {FINAL_OUTPUT_PATH}")

if __name__ == "__main__":
    asyncio.run(main())
