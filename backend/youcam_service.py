import os
import time
import logging
import httpx
from typing import Optional, Dict, Any

# Configure structured safe logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("youcam_service")

YOUCAM_API_KEY = os.environ.get("YOUCAM_API_KEY", "").strip()
YOUCAM_API_ENDPOINT = os.environ.get("YOUCAM_API_ENDPOINT", "https://api.perfectcorp.com/v1/apparel-vto").strip()

class YouCamVTOService:
    """
    YouCam Apparel Virtual Try-On API Service.
    
    Architectural distinction:
    - REAL YOUCAM API PATH: Invoked when YOUCAM_API_KEY is configured in the environment.
      Dispatches live HTTP POST requests to the PerfectCorp Apparel VTO simulation endpoint.
    - DEMO MODE CACHE: Used when running offline or in demo sandbox without external cloud credentials.
      Returns curated, high-fidelity deterministic try-on simulation assets.
    """
    def __init__(self):
        self.api_key = YOUCAM_API_KEY
        self.endpoint = YOUCAM_API_ENDPOINT
        self.is_live = bool(self.api_key and self.api_key not in ("mock_key", "your_youcam_api_key_here"))
        
        logger.info(f"YouCamVTOService initialized. Mode: {'LIVE_API' if self.is_live else 'DEMO_MODE (Cached)'} | Endpoint: {self.endpoint}")

        # Deterministic simulation assets for approved demo scenarios
        self.cached_renders = {
            "prod_black_structured_blazer": "/static/vto/vto_structured_black_68.png",
            "prod_softer_structured_blazer": "/static/vto/vto_soft_black_89.png",
            "prod_relaxed_navy_blazer": "/static/vto/vto_navy_relaxed_73.png",
            "prod_charcoal_minimal_blazer": "/static/vto/vto_charcoal_minimal_79.png",
            "prod_ivory_silk_shirt": "/static/vto/vto_ivory_shirt.png",
            "prod_black_trousers": "/static/vto/vto_black_trousers.png",
            "prod_olive_tailored_jacket": "/static/vto/vto_olive_jacket.png",
            "prod_camel_cashmere_blazer": "/static/vto/vto_camel_blazer.png",
            "prod_cobalt_knit_polo": "/static/vto/vto_knit_polo.png"
        }

    async def generate_vto(
        self,
        user_photo_url: str,
        garment_image_url: str,
        product_id: str,
        category: str = "upper_body"
    ) -> Dict[str, Any]:
        """
        Executes a visual try-on simulation pass.
        Logs safe diagnostic details (endpoint, status, latency) without exposing secrets.
        """
        start_time = time.time()
        fallback_render = self.cached_renders.get(product_id, "/static/vto/vto_structured_black_68.png")

        # 1. DEMO MODE PATH (Safe, offline-guaranteed)
        if not self.is_live:
            logger.info(f"[DEMO MODE] Resolving cached try-on asset for product_id='{product_id}'")
            return {
                "status": "success",
                "mode": "DEMO_MODE",
                "is_live_api": False,
                "image_url": fallback_render,
                "vto_engine": "YouCam Apparel Virtual Try-On (Demo Mode)",
                "product_id": product_id
            }

        # 2. REAL YOUCAM LIVE API PATH
        logger.info(f"[LIVE API] Starting YouCam Apparel VTO request -> Endpoint: {self.endpoint}/simulate (Product: {product_id})")
        try:
            async with httpx.AsyncClient(timeout=18.0) as client:
                headers = {
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                }
                payload = {
                    "model_image": user_photo_url,
                    "garment_image": garment_image_url,
                    "category": category,
                    "resolution": "high_res",
                    "preserve_pose": True
                }

                response = await client.post(
                    f"{self.endpoint}/simulate",
                    json=payload,
                    headers=headers
                )

                latency = int((time.time() - start_time) * 1000)
                logger.info(f"[LIVE API] YouCam response received. HTTP Status: {response.status_code} (Latency: {latency}ms)")

                if response.status_code == 200:
                    data = response.json()
                    result_url = data.get("result_image_url") or data.get("image_url") or fallback_render
                    asset_id = data.get("task_id", data.get("id", "vto_live_ok"))
                    logger.info(f"[LIVE API SUCCESS] Try-on generated. Ref ID: {asset_id}")
                    return {
                        "status": "success",
                        "mode": "LIVE_API",
                        "is_live_api": True,
                        "image_url": result_url,
                        "vto_engine": "YouCam Apparel Virtual Try-On (Live Cloud)",
                        "product_id": product_id,
                        "reference_id": str(asset_id)
                    }
                else:
                    logger.warning(f"[LIVE API FALLBACK] Non-200 status ({response.status_code}). Switching to safe cached asset.")
                    return {
                        "status": "fallback",
                        "mode": "DEMO_MODE",
                        "is_live_api": False,
                        "image_url": fallback_render,
                        "vto_engine": "YouCam Apparel Virtual Try-On (Demo Fallback)",
                        "product_id": product_id
                    }

        except Exception as e:
            logger.error(f"[LIVE API ERROR] Request failed: {type(e).__name__}. Falling back to safe cached asset.")
            return {
                "status": "fallback",
                "mode": "DEMO_MODE",
                "is_live_api": False,
                "image_url": fallback_render,
                "vto_engine": "YouCam Apparel Virtual Try-On (Demo Fallback)",
                "product_id": product_id
            }

youcam_service = YouCamVTOService()
