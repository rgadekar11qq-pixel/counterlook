from typing import Dict, List
from models import CatalogProduct

PRODUCTS: Dict[str, CatalogProduct] = {
    # HERO DEMO STARTING LOOK
    "prod_black_structured_blazer": CatalogProduct(
        id="prod_black_structured_blazer",
        name="Structured Black Peak-Lapel Blazer",
        category="blazer",
        brand="Vane Studio",
        color="Onyx Black",
        silhouette="rigid_structured",
        fabric="Heavy Wool Blend with Padded Shoulders",
        formality=0.95,
        approachability=0.55,
        professionalism=0.96,
        confidence=0.88,
        creativity=0.30,
        minimalism=0.75,
        price=395,
        image_url="/static/products/prod_black_structured.png",
        vto_render_url="/static/vto/vto_structured_black_68.png",
        description="A sharp double-breasted black blazer with structured shoulder pads, peaked lapels, and clean tailored lines.",
        style_tags=["Tailored", "Power Dressing", "Formal", "Structured"],
        trade_offs={
            "advantage": "Maximizes executive authority and strong presence.",
            "bottleneck": "Shoulder rigidity and high structure create an unapproachable visual impression."
        }
    ),
    
    # COUNTERFACTUAL ALTERNATIVE B (THE OPTIMAL WINNER)
    "prod_softer_structured_blazer": CatalogProduct(
        id="prod_softer_structured_blazer",
        name="Soft-Tailored Fluid Black Blazer",
        category="blazer",
        brand="Kallisto Design",
        color="Onyx Black",
        silhouette="soft_tailored",
        fabric="Lightweight Wool Blend with Natural Soft Shoulder",
        formality=0.90,
        approachability=0.88,
        professionalism=0.92,
        confidence=0.86,
        creativity=0.45,
        minimalism=0.85,
        price=420,
        image_url="/static/products/prod_soft_black.png",
        vto_render_url="/static/vto/vto_soft_black_89.png",
        description="Modern tailoring with natural soft shoulders, gently curved notch lapels, and fluid drape that balances authority with warmth.",
        style_tags=["Soft Tailoring", "Modern Executive", "Approachable Formal"],
        trade_offs={
            "advantage": "Retains formal black palette while eliminating severe shoulder tension.",
            "bottleneck": "Slightly less rigid than heavy double-breasted cuts."
        }
    ),

    # COUNTERFACTUAL ALTERNATIVE A
    "prod_relaxed_navy_blazer": CatalogProduct(
        id="prod_relaxed_navy_blazer",
        name="Relaxed Unstructured Navy Blazer",
        category="blazer",
        brand="Norden Tailoring",
        color="Midnight Navy",
        silhouette="relaxed_unstructured",
        fabric="Washed Wool-Linen Blend",
        formality=0.74,
        approachability=0.82,
        professionalism=0.78,
        confidence=0.72,
        creativity=0.58,
        minimalism=0.70,
        price=340,
        image_url="/static/products/prod_navy_relaxed.png",
        vto_render_url="/static/vto/vto_navy_relaxed_73.png",
        description="Unlined casual blazer in deep midnight navy with patch pockets and a relaxed shoulder line.",
        style_tags=["Smart Casual", "Soft Navy", "Modern Office"]
    ),

    # COUNTERFACTUAL ALTERNATIVE C
    "prod_charcoal_minimal_blazer": CatalogProduct(
        id="prod_charcoal_minimal_blazer",
        name="Minimal Drape Charcoal Jacket",
        category="blazer",
        brand="Arc & Form",
        color="Heather Charcoal",
        silhouette="minimal_drape",
        fabric="Charcoal Wool Twill",
        formality=0.86,
        approachability=0.72,
        professionalism=0.88,
        confidence=0.80,
        creativity=0.50,
        minimalism=0.90,
        price=380,
        image_url="/static/products/prod_charcoal_minimal.png",
        vto_render_url="/static/vto/vto_charcoal_minimal_79.png",
        description="Clean-lined single-button charcoal wool jacket with concealed closure and slim notch lapels.",
        style_tags=["Minimalist", "Monochrome", "Sleek Formal"]
    ),

    # MORE CATALOG ITEMS FOR BROWSING
    "prod_ivory_silk_shirt": CatalogProduct(
        id="prod_ivory_silk_shirt",
        name="Pure Silk Woven Blouse",
        category="shirt",
        brand="Kallisto Design",
        color="Soft Ivory",
        silhouette="soft_tailored",
        fabric="100% Mulberry Silk",
        formality=0.88,
        approachability=0.85,
        professionalism=0.90,
        confidence=0.80,
        creativity=0.40,
        minimalism=0.85,
        price=210,
        image_url="/static/products/prod_ivory_shirt.png",
        vto_render_url="/static/vto/vto_ivory_shirt.png",
        description="Smooth ivory silk blouse with concealed buttons and a soft collar line.",
        style_tags=["Pure Silk", "Luminous", "Warm Formal"]
    ),

    "prod_tailored_black_trousers": CatalogProduct(
        id="prod_tailored_black_trousers",
        name="High-Rise Fluid Wool Trousers",
        category="trousers",
        brand="Vane Studio",
        color="Onyx Black",
        silhouette="soft_tailored",
        fabric="Fine Wool Blend",
        formality=0.92,
        approachability=0.78,
        professionalism=0.94,
        confidence=0.85,
        creativity=0.30,
        minimalism=0.90,
        price=260,
        image_url="/static/products/prod_black_trousers.png",
        vto_render_url="/static/vto/vto_black_trousers.png",
        description="Clean high-waisted front-pleat trousers with a straight wide-leg fall.",
        style_tags=["Tailored", "Clean Fall", "Executive Essential"]
    ),

    "prod_olive_tailored_jacket": CatalogProduct(
        id="prod_olive_tailored_jacket",
        name="Structured Olive Poplin Overshirt",
        category="blazer",
        brand="Arc & Form",
        color="Muted Olive",
        silhouette="minimal_drape",
        fabric="Compact Cotton Poplin",
        formality=0.65,
        approachability=0.80,
        professionalism=0.70,
        confidence=0.75,
        creativity=0.82,
        minimalism=0.70,
        price=290,
        image_url="/static/products/prod_olive_jacket.png",
        vto_render_url="/static/vto/vto_olive_jacket.png",
        description="Contemporary tailored utility jacket in earthy muted olive tones.",
        style_tags=["Creative Formal", "Earth Tones", "Modern Tailoring"]
    ),

    "prod_camel_cashmere_blazer": CatalogProduct(
        id="prod_camel_cashmere_blazer",
        name="Cashmere Blend Camel Blazer",
        category="blazer",
        brand="Norden Tailoring",
        color="Warm Camel",
        silhouette="soft_tailored",
        fabric="Cashmere Wool Blend",
        formality=0.88,
        approachability=0.90,
        professionalism=0.89,
        confidence=0.85,
        creativity=0.60,
        minimalism=0.80,
        price=540,
        image_url="/static/products/prod_camel_blazer.png",
        vto_render_url="/static/vto/vto_camel_blazer.png",
        description="Camel wool-cashmere single-breasted blazer with classic buttons.",
        style_tags=["Warm Camel", "Elevated Formal", "Tactile"]
    ),

    "prod_cobalt_knit_polo": CatalogProduct(
        id="prod_cobalt_knit_polo",
        name="Fine Gauge Merino Knit Polo",
        category="shirt",
        brand="Kallisto Design",
        color="Deep Cobalt",
        silhouette="relaxed_unstructured",
        fabric="Merino Wool Knit",
        formality=0.70,
        approachability=0.85,
        professionalism=0.75,
        confidence=0.80,
        creativity=0.70,
        minimalism=0.85,
        price=180,
        image_url="/static/products/prod_knit_polo.png",
        vto_render_url="/static/vto/vto_knit_polo.png",
        description="Fine knit shirt with clean open collar neckline.",
        style_tags=["Smart Knitwear", "Cobalt", "Texture Layer"]
    )
}

def get_product(product_id: str) -> CatalogProduct:
    return PRODUCTS.get(product_id, PRODUCTS["prod_black_structured_blazer"])

def list_all_products() -> List[CatalogProduct]:
    return list(PRODUCTS.values())
