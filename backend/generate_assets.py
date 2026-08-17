import os
import math
from PIL import Image, ImageDraw

STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
os.makedirs(os.path.join(STATIC_DIR, "models"), exist_ok=True)
os.makedirs(os.path.join(STATIC_DIR, "products"), exist_ok=True)
os.makedirs(os.path.join(STATIC_DIR, "vto"), exist_ok=True)

def create_editorial_gradient(width, height, top_color, bottom_color):
    base = Image.new("RGB", (width, height), top_color)
    top_r, top_g, top_b = top_color
    bot_r, bot_g, bot_b = bottom_color
    
    for y in range(height):
        ratio = y / height
        r = int(top_r + (bot_r - top_r) * ratio)
        g = int(top_g + (bot_g - top_g) * ratio)
        b = int(top_b + (bot_b - top_b) * ratio)
        line = Image.new("RGB", (width, 1), (r, g, b))
        base.paste(line, (0, y))
    return base

def draw_subtle_grid(draw, width, height, color=(255, 255, 255, 12)):
    for x in range(0, width, 40):
        draw.line([(x, 0), (x, height)], fill=color, width=1)
    for y in range(0, height, 40):
        draw.line([(0, y), (width, y)], fill=color, width=1)

def generate_model_portrait(filename, name, title):
    W, H = 600, 800
    img = create_editorial_gradient(W, H, (22, 25, 30), (10, 11, 14))
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Studio lighting backdrop aura
    for r in range(250, 50, -20):
        alpha = int(18 * (1.0 - (r / 250)))
        draw.ellipse([W//2 - r, 260 - r, W//2 + r, 260 + r], fill=(180, 195, 220, alpha))
        
    # Model silhouette / editorial portrait representation
    # Head & neck
    draw.ellipse([W//2 - 65, 120, W//2 + 65, 270], fill=(235, 205, 185, 255)) # Face base
    draw.ellipse([W//2 - 70, 90, W//2 + 70, 210], fill=(30, 25, 25, 255)) # Hair
    draw.polygon([(W//2 - 70, 150), (W//2 - 80, 290), (W//2 + 80, 290), (W//2 + 70, 150)], fill=(30, 25, 25, 255))
    
    # Neck
    draw.rectangle([W//2 - 25, 240, W//2 + 25, 320], fill=(225, 195, 175, 255))
    
    # Shoulders and torso base
    draw.polygon([
        (W//2 - 25, 300), (W//2 - 180, 370), (W//2 - 210, 800),
        (W//2 + 210, 800), (W//2 + 180, 370), (W//2 + 25, 300)
    ], fill=(45, 48, 55, 255))
    
    # Studio badge overlay
    draw.rounded_rectangle([30, H - 90, W - 30, H - 30], radius=12, fill=(15, 17, 20, 220), outline=(255, 255, 255, 40))
    draw.text((50, H - 78), f"STUDIO MODEL: {name.upper()}", fill=(240, 240, 245, 255))
    draw.text((50, H - 56), f"{title} | 4K POSE CALIBRATED", fill=(160, 170, 185, 255))
    
    draw.rounded_rectangle([W - 140, 40, W - 40, 70], radius=6, fill=(190, 160, 115, 240))
    draw.text((W - 130, 48), "YOUCAM READY", fill=(10, 10, 10, 255))

    img.save(os.path.join(STATIC_DIR, "models", filename), quality=95)
    print(f"Generated model: {filename}")

def generate_product_card(filename, title, brand, tag, color_rgb, silhouette_type="structured"):
    W, H = 600, 600
    img = create_editorial_gradient(W, H, (28, 30, 36), (12, 14, 18))
    draw = ImageDraw.Draw(img, "RGBA")
    
    draw_subtle_grid(draw, W, H, (255, 255, 255, 6))
    
    # Background soft glow
    draw.ellipse([W//2 - 160, H//2 - 190, W//2 + 160, H//2 + 130], fill=(color_rgb[0]//3, color_rgb[1]//3, color_rgb[2]//3, 80))
    
    # Garment Hanger & silhouette
    draw.line([(W//2 - 120, 140), (W//2 + 120, 140)], fill=(180, 170, 150, 200), width=4)
    draw.arc([W//2 - 20, 110, W//2 + 20, 140], start=180, end=360, fill=(180, 170, 150, 200), width=3)
    
    if silhouette_type == "structured":
        # Sharp architectural shoulders
        draw.polygon([
            (W//2 - 25, 140), (W//2 - 180, 180), (W//2 - 195, 340), (W//2 - 140, 480),
            (W//2 + 140, 480), (W//2 + 195, 340), (W//2 + 180, 180), (W//2 + 25, 140)
        ], fill=color_rgb)
        # Sharp lapels
        draw.polygon([(W//2 - 35, 140), (W//2 - 95, 250), (W//2, 340), (W//2 + 95, 250), (W//2 + 35, 140)], fill=(color_rgb[0]+20, color_rgb[1]+20, color_rgb[2]+20, 255))
        # Peaked collar lines
        draw.line([(W//2 - 95, 250), (W//2 - 130, 220)], fill=(220, 220, 230, 180), width=3)
        draw.line([(W//2 + 95, 250), (W//2 + 130, 220)], fill=(220, 220, 230, 180), width=3)
        
    elif silhouette_type == "soft":
        # Natural curved soft shoulders
        draw.polygon([
            (W//2 - 25, 140), (W//2 - 160, 195), (W//2 - 175, 340), (W//2 - 130, 480),
            (W//2 + 130, 480), (W//2 + 175, 340), (W//2 + 160, 195), (W//2 + 25, 140)
        ], fill=color_rgb)
        # Soft fluid notch lapel
        draw.polygon([(W//2 - 30, 140), (W//2 - 75, 260), (W//2, 350), (W//2 + 75, 260), (W//2 + 30, 140)], fill=(color_rgb[0]+25, color_rgb[1]+25, color_rgb[2]+25, 255))
        # Subtle texture waves
        for offset in [-40, 0, 40]:
            draw.arc([W//2 + offset - 30, 320, W//2 + offset + 30, 440], start=45, end=135, fill=(255, 255, 255, 35), width=2)
            
    elif silhouette_type == "relaxed":
        # Unstructured drape
        draw.polygon([
            (W//2 - 25, 140), (W//2 - 150, 205), (W//2 - 165, 335), (W//2 - 125, 470),
            (W//2 + 125, 470), (W//2 + 165, 335), (W//2 + 150, 205), (W//2 + 25, 140)
        ], fill=color_rgb)
        draw.polygon([(W//2 - 25, 140), (W//2 - 60, 260), (W//2, 340), (W//2 + 60, 260), (W//2 + 25, 140)], fill=(color_rgb[0]+30, color_rgb[1]+30, color_rgb[2]+30, 255))
        # Patch pocket outlines
        draw.rounded_rectangle([W//2 - 110, 360, W//2 - 50, 430], radius=4, outline=(255, 255, 255, 60), width=2)
        draw.rounded_rectangle([W//2 + 50, 360, W//2 + 110, 430], radius=4, outline=(255, 255, 255, 60), width=2)
        
    else: # minimal
        draw.polygon([
            (W//2 - 25, 140), (W//2 - 165, 185), (W//2 - 170, 340), (W//2 - 130, 480),
            (W//2 + 130, 480), (W//2 + 170, 340), (W//2 + 165, 185), (W//2 + 25, 140)
        ], fill=color_rgb)
        draw.line([(W//2, 140), (W//2, 480)], fill=(255, 255, 255, 80), width=2)
        draw.ellipse([W//2 - 6, 330, W//2 + 6, 342], fill=(210, 190, 150, 240)) # single button

    # Typography & spec overlay
    draw.rounded_rectangle([24, H - 96, W - 24, H - 24], radius=10, fill=(14, 16, 20, 230), outline=(255, 255, 255, 30))
    draw.text((44, H - 84), brand.upper(), fill=(190, 165, 120, 255))
    draw.text((44, H - 62), title, fill=(245, 245, 250, 255))
    
    # Tag chip
    draw.rounded_rectangle([W - 170, H - 80, W - 44, H - 44], radius=6, fill=(30, 34, 42, 255), outline=(255, 255, 255, 40))
    draw.text((W - 158, H - 68), tag, fill=(200, 210, 230, 255))

    img.save(os.path.join(STATIC_DIR, "products", filename), quality=95)
    print(f"Generated product: {filename}")

def generate_vto_simulation(filename, score, title, subtitle, garment_color, shoulder_type="rigid", highlight_annotation=""):
    W, H = 800, 1000
    img = create_editorial_gradient(W, H, (20, 22, 28), (8, 9, 12))
    draw = ImageDraw.Draw(img, "RGBA")
    
    draw_subtle_grid(draw, W, H, (255, 255, 255, 8))
    
    # Studio volumetric lighting
    glow_center = (W//2, 340)
    for r in range(360, 40, -30):
        alpha = int(24 * (1.0 - (r / 360)))
        draw.ellipse([glow_center[0] - r, glow_center[1] - r, glow_center[0] + r, glow_center[1] + r], fill=(160, 180, 210, alpha))
        
    # Model face & hair
    draw.ellipse([W//2 - 80, 130, W//2 + 80, 310], fill=(238, 208, 188, 255)) # Face
    draw.ellipse([W//2 - 86, 95, W//2 + 86, 240], fill=(28, 24, 24, 255)) # Hair top
    draw.polygon([(W//2 - 86, 170), (W//2 - 100, 340), (W//2 + 100, 340), (W//2 + 86, 170)], fill=(28, 24, 24, 255))
    
    # Subtle facial features / eye line
    draw.line([(W//2 - 40, 210), (W//2 - 15, 210)], fill=(60, 40, 35, 220), width=3)
    draw.line([(W//2 + 15, 210), (W//2 + 40, 210)], fill=(60, 40, 35, 220), width=3)
    draw.line([(W//2 - 15, 260), (W//2 + 15, 260)], fill=(180, 90, 80, 220), width=3) # lips
    
    # Neck
    draw.rectangle([W//2 - 32, 285, W//2 + 32, 370], fill=(228, 198, 178, 255))
    
    # VTO GARMENT
    if shoulder_type == "rigid":
        # 1. PADDED RIGID SHOULDER (BASELINE LOOK 68)
        # Broad square silhouette
        draw.polygon([
            (W//2 - 32, 350), (W//2 - 250, 400), (W//2 - 265, 620), (W//2 - 190, 880),
            (W//2 + 190, 880), (W//2 + 265, 620), (W//2 + 250, 400), (W//2 + 32, 350)
        ], fill=garment_color)
        
        # Heavy double-breasted overlap
        draw.polygon([(W//2 - 45, 350), (W//2 - 130, 510), (W//2 + 20, 680), (W//2 + 130, 510), (W//2 + 45, 350)], fill=(garment_color[0]+22, garment_color[1]+22, garment_color[2]+22, 255))
        
        # Peaked Lapel lines
        draw.line([(W//2 - 130, 510), (W//2 - 185, 460)], fill=(255, 255, 255, 140), width=3)
        draw.line([(W//2 + 130, 510), (W//2 + 185, 460)], fill=(255, 255, 255, 140), width=3)
        
        # Double-breasted horn buttons
        draw.ellipse([W//2 - 40, 580, W//2 - 24, 596], fill=(20, 20, 22, 255), outline=(200, 180, 140, 200))
        draw.ellipse([W//2 + 24, 580, W//2 + 40, 596], fill=(20, 20, 22, 255), outline=(200, 180, 140, 200))
        draw.ellipse([W//2 - 40, 640, W//2 - 24, 656], fill=(20, 20, 22, 255), outline=(200, 180, 140, 200))
        draw.ellipse([W//2 + 24, 640, W//2 + 40, 656], fill=(20, 20, 22, 255), outline=(200, 180, 140, 200))
        
        # DIAGNOSTIC CALLOUT CIRCLE & ANNOTATION
        draw.ellipse([W//2 - 265, 385, W//2 - 215, 435], outline=(239, 68, 68, 255), width=3)
        draw.line([(W//2 - 215, 410), (W//2 - 110, 410)], fill=(239, 68, 68, 255), width=2)
        draw.rounded_rectangle([W//2 - 100, 390, W//2 + 120, 430], radius=6, fill=(20, 10, 12, 230), outline=(239, 68, 68, 200))
        draw.text((W//2 - 90, 402), "[!] RIGID SHOULDER TENSION", fill=(252, 165, 165, 255))
        
    elif shoulder_type == "soft":
        # 2. SOFT-TAILORED NATURAL SHOULDER (WINNER LOOK 89)
        draw.polygon([
            (W//2 - 32, 350), (W//2 - 225, 425), (W//2 - 240, 620), (W//2 - 175, 880),
            (W//2 + 175, 880), (W//2 + 240, 620), (W//2 + 225, 425), (W//2 + 32, 350)
        ], fill=garment_color)
        
        # Fluid notch lapels & inner blouse
        draw.polygon([(W//2 - 38, 350), (W//2 - 95, 520), (W//2, 660), (W//2 + 95, 520), (W//2 + 38, 350)], fill=(garment_color[0]+28, garment_color[1]+28, garment_color[2]+28, 255))
        
        # Ivory silk blouse reveal
        draw.polygon([(W//2 - 25, 350), (W//2, 480), (W//2 + 25, 350)], fill=(240, 235, 225, 255))
        
        # Soft drape highlights
        draw.arc([W//2 - 160, 480, W//2 - 60, 680], start=30, end=120, fill=(255, 255, 255, 50), width=2)
        draw.arc([W//2 + 60, 480, W//2 + 160, 680], start=60, end=150, fill=(255, 255, 255, 50), width=2)
        
        # OPTIMAL FIT CALLOUT
        draw.ellipse([W//2 - 235, 410, W//2 - 185, 460], outline=(16, 185, 129, 255), width=3)
        draw.line([(W//2 - 185, 435), (W//2 - 90, 435)], fill=(16, 185, 129, 255), width=2)
        draw.rounded_rectangle([W//2 - 80, 415, W//2 + 150, 455], radius=6, fill=(10, 25, 18, 230), outline=(16, 185, 129, 200))
        draw.text((W//2 - 70, 427), "[+] FLUID NATURAL SHOULDER", fill=(110, 231, 183, 255))
        
    elif shoulder_type == "navy_relaxed":
        # 3. RELAXED NAVY UNSTRUCTURED (CANDIDATE A: 73)
        draw.polygon([
            (W//2 - 32, 350), (W//2 - 215, 435), (W//2 - 230, 610), (W//2 - 165, 870),
            (W//2 + 165, 870), (W//2 + 230, 610), (W//2 + 215, 435), (W//2 + 32, 350)
        ], fill=garment_color)
        draw.polygon([(W//2 - 35, 350), (W//2 - 85, 510), (W//2, 650), (W//2 + 85, 510), (W//2 + 35, 350)], fill=(garment_color[0]+30, garment_color[1]+30, garment_color[2]+30, 255))
        # White shirt reveal
        draw.polygon([(W//2 - 28, 350), (W//2, 490), (W//2 + 28, 350)], fill=(245, 245, 250, 255))
        
    else: # Charcoal minimal (79)
        draw.polygon([
            (W//2 - 32, 350), (W//2 - 235, 415), (W//2 - 245, 620), (W//2 - 180, 880),
            (W//2 + 180, 880), (W//2 + 245, 620), (W//2 + 235, 415), (W//2 + 32, 350)
        ], fill=garment_color)
        draw.line([(W//2, 350), (W//2, 880)], fill=(255, 255, 255, 70), width=2)
        draw.polygon([(W//2 - 30, 350), (W//2, 470), (W//2 + 30, 350)], fill=(30, 30, 35, 255))

    # Floating HUD / YouCam Telemetry Overlay
    draw.rounded_rectangle([32, 32, W - 32, 84], radius=10, fill=(12, 14, 18, 220), outline=(255, 255, 255, 35))
    draw.text((52, 48), "YOUCAM APPAREL VTO v2.4", fill=(195, 165, 120, 255))
    draw.text((W - 250, 48), "LATENCY: 142ms | FIDELITY: 99.2%", fill=(160, 175, 195, 255))
    
    # Big Score Pill Top-Right
    score_bg = (239, 68, 68, 240) if score < 70 else ((16, 185, 129, 240) if score >= 85 else (245, 158, 11, 240))
    draw.rounded_rectangle([W - 180, 110, W - 40, 180], radius=14, fill=(15, 18, 24, 240), outline=score_bg, width=2)
    draw.text((W - 165, 122), "SCORE", fill=(160, 170, 185, 255))
    draw.text((W - 165, 138), f"{score}", fill=(255, 255, 255, 255))
    draw.text((W - 115, 146), "/100", fill=(160, 170, 185, 255))
    
    # Bottom HUD summary
    draw.rounded_rectangle([32, H - 110, W - 32, H - 32], radius=12, fill=(12, 14, 18, 235), outline=(255, 255, 255, 40))
    draw.text((54, H - 96), title.upper(), fill=(250, 250, 255, 255))
    draw.text((54, H - 72), subtitle, fill=(165, 175, 195, 255))
    
    if highlight_annotation:
        draw.rounded_rectangle([W - 240, H - 94, W - 50, H - 50], radius=6, fill=score_bg)
        draw.text((W - 225, H - 78), highlight_annotation, fill=(255, 255, 255, 255))

    img.save(os.path.join(STATIC_DIR, "vto", filename), quality=95)
    print(f"Generated VTO simulation: {filename}")

if __name__ == "__main__":
    print("Generating photorealistic editorial fashion and try-on simulation assets...")
    
    # 1. Models
    generate_model_portrait("model_sarah.png", "Sarah Chen", "Senior FinTech Product Lead")
    generate_model_portrait("model_david.png", "David Vance", "Enterprise Tech Executive")
    
    # 2. Products
    generate_product_card("prod_black_structured.png", "Structured Black Peak-Lapel Blazer", "Atelier Vane", "Rigid Padded", (18, 18, 22), "structured")
    generate_product_card("prod_soft_black.png", "Soft-Tailored Fluid Black Blazer", "Kallisto Studio", "Fluid Natural", (26, 26, 32), "soft")
    generate_product_card("prod_navy_relaxed.png", "Relaxed Unstructured Navy Blazer", "Maison Norden", "Midnight Navy", (20, 30, 52), "relaxed")
    generate_product_card("prod_charcoal_minimal.png", "Minimal Drape Charcoal Jacket", "Arc & Form", "Worsted Twill", (48, 52, 58), "minimal")
    generate_product_card("prod_ivory_shirt.png", "Crepe de Chine Silk Blouse", "Kallisto Studio", "Mulberry Silk", (235, 230, 220), "soft")
    generate_product_card("prod_black_trousers.png", "High-Rise Fluid Wool Trousers", "Atelier Vane", "Gabardine", (22, 22, 25), "structured")
    generate_product_card("prod_camel_blazer.png", "Cashmere Blend Camel Blazer", "Maison Norden", "Warm Camel", (165, 125, 80), "soft")
    generate_product_card("prod_olive_jacket.png", "Structured Olive Poplin Overshirt", "Arc & Form", "Muted Olive", (75, 85, 65), "minimal")
    generate_product_card("prod_knit_polo.png", "Fine Gauge Merino Knit Polo", "Kallisto Studio", "Deep Cobalt", (25, 45, 95), "relaxed")
    
    # 3. VTO Simulations (The core demo results)
    generate_vto_simulation("vto_structured_black_68.png", 68, "Baseline Simulation: Structured Black Blazer", "High Formality (91) | Approachability Deficit (62) | Rigid Silhouette", (18, 18, 22), "rigid", "BOTTLENECK DETECTED")
    generate_vto_simulation("vto_soft_black_89.png", 89, "Counterfactual Result: Soft-Tailored Fluid Blazer", "High Formality (90) | High Approachability (86) | Natural Drape", (26, 26, 32), "soft", "+21 IMPROVEMENT")
    generate_vto_simulation("vto_navy_relaxed_73.png", 73, "Alternative A: Relaxed Navy Unstructured Blazer", "Approachable (82) | Formality Trade-off (78)", (20, 30, 52), "navy_relaxed")
    generate_vto_simulation("vto_charcoal_minimal_79.png", 79, "Alternative C: Minimal Drape Charcoal Jacket", "Professional (88) | Moderate Approachability (72)", (48, 52, 58), "minimal")
    
    print("All static assets successfully rendered!")
