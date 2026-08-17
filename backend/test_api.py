import asyncio
import httpx
from main import app
from catalog import get_product

async def test_backend():
    print("Testing CounterLook Backend...")
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        # 1. Health check
        res = await client.get("/")
        print("Root response:", res.status_code, res.json())
        assert res.status_code == 200
        
        # 2. Products list
        res = await client.get("/api/products")
        print("Products count:", len(res.json()))
        assert len(res.json()) >= 4
        
        # 3. Context analysis (Agent 1)
        res = await client.post("/api/context", json={
            "occasion": "job_interview",
            "prompt": "Senior FinTech Product Lead",
            "goals": {"professional": 0.90, "approachable": 0.85}
        })
        context_data = res.json()
        print("Context parsed:", context_data["occasion_label"], context_data["goals"])
        assert res.status_code == 200
        
        # 4. Simulate Baseline Outfit (Agent 2 + YouCam)
        res = await client.post("/api/simulate", json={
            "product_id": "prod_black_structured_blazer",
            "user_context": context_data
        })
        sim_data = res.json()
        print("Baseline Simulation Score:", sim_data["total_score"])
        print("Primary Issue:", sim_data["diagnosis"]["primary_issue"])
        assert sim_data["total_score"] == 68
        assert "Silhouette is highly structured" in sim_data["diagnosis"]["primary_issue"]
        
        # 5. Counterfactual Optimization Loop (Agent 3)
        res = await client.post("/api/counterfactual", json={
            "product_id": "prod_black_structured_blazer",
            "baseline_score": sim_data["total_score"],
            "context": context_data
        })
        cf_data = res.json()
        print("Counterfactual Winning Candidate:", cf_data["winning_candidate"]["product"]["name"])
        print("Winning Score:", cf_data["winning_score"])
        print("Score Improvement Delta:", cf_data["improvement_delta"])
        assert cf_data["winning_score"] == 89
        assert cf_data["improvement_delta"] == 21
        
        # 6. Full Orchestration Test
        res = await client.post("/api/orchestrate", json={
            "product_id": "prod_black_structured_blazer",
            "occasion": "job_interview"
        })
        orch_data = res.json()
        print("Full Orchestration Delta:", orch_data["counterfactual"]["improvement_delta"])
        assert orch_data["counterfactual"]["improvement_delta"] == 21

    print("\n[SUCCESS] ALL BACKEND TESTS & DETERMINISTIC PIPELINES PASSED PERFECTLY!")

if __name__ == "__main__":
    asyncio.run(test_backend())
