# CounterLook

> **Agentic Counterfactual Visual Simulation & Decision Engine**  
> *"CounterLook doesn't just recommend a look. It tests alternatives on you, finds the visual trade-off, and proves a better choice."*

---

## 1. The Problem

Online shoppers can see a product on a generic model, but cannot reliably evaluate how that appearance choice will perform in a specific, high-stakes context (such as an executive job interview or critical keynote).

Existing solutions either:
1. Provide static virtual try-on without diagnostic evaluation.
2. Rely on generic chat styling text that cannot visually test or prove alternative cuts.

Shoppers are left uncertain about subtle visual friction points (for example, severe shoulder rigidity reducing interpersonal warmth).

---

## 2. The Solution

**CounterLook** combines **YouCam Apparel Virtual Try-On** with an **agentic counterfactual optimization loop**.

Instead of merely asking *"Does this look good?"*, CounterLook asks:
> **"What is the primary visual trade-off holding this choice back, and what happens if we experimentally modify it on you?"**

---

## 3. The Core Loop

```
UNDERSTAND INTENT
      ↓
SIMULATE WITH YOUCAM VTO
      ↓
DIAGNOSE FRICTION (Visual Decision Agent)
      ↓
FORMULATE COUNTERFACTUAL HYPOTHESIS
      ↓
TEST 3 CANDIDATE ALTERNATIVES (YouCam VTO)
      ↓
COMPARE TRADEOFFS (Deterministic Engine)
      ↓
PROVE THE WINNER (+21 Point Improvement)
```

---

## 4. YouCam Virtual Try-On Integration & Fallback Transparency

YouCam is the **empirical visual simulation layer** of the decision engine.

### Live API vs Demo Mode Architecture
- **REAL YOUCAM API**: When `YOUCAM_API_KEY` is configured in `.env`, the backend dispatches live HTTP requests to the YouCam Apparel Virtual Try-On simulation endpoint to render custom models and garments.
- **DEMO MODE (Cached)**: When running offline or in an unauthenticated evaluation sandbox, CounterLook relies on a pre-generated, high-fidelity deterministic try-on cache. The application clearly distinguishes between live cloud execution and cached demo mode in telemetry logs.

---

## 5. System Architecture

```
                                  ┌───────────────────────────┐
                                  │      User Intent / Goal   │
                                  └─────────────┬─────────────┘
                                                │
                                                ▼
                                  ┌───────────────────────────┐
                                  │   AGENT 1: Context Agent  │
                                  └─────────────┬─────────────┘
                                                │
                                                ▼
┌──────────────────────────┐      ┌───────────────────────────┐
│ Starting Catalog Product │ ───► │  YouCam Apparel VTO v2.4  │
└──────────────────────────┘      └─────────────┬─────────────┘
                                                │  Visual Evidence
                                                ▼
                                  ┌───────────────────────────┐
                                  │ AGENT 2: Decision Agent   │
                                  │ (Friction & Bottleneck)   │
                                  └─────────────┬─────────────┘
                                                │  Rigid Silhouette Detected
                                                ▼
                                  ┌───────────────────────────┐
                                  │ AGENT 3: Counterfactual   │
                                  │ (Optimization Loop)       │
                                  └─────────────┬─────────────┘
                                                │
                 ┌──────────────────────────────┼──────────────────────────────┐
                 ▼                              ▼                              ▼
     ┌───────────────────────┐      ┌───────────────────────┐      ┌───────────────────────┐
     │ Alternative A: Navy   │      │ Alternative B: Soft   │      │ Alternative C: Charc  │
     │ (YouCam VTO Pass)     │      │ (YouCam VTO Pass)     │      │ (YouCam VTO Pass)     │
     └───────────┬───────────┘      └───────────┬───────────┘      └───────────┬───────────┘
                 │                              │                              │
                 └──────────────────────────────┼──────────────────────────────┘
                                                │
                                                ▼
                                  ┌───────────────────────────┐
                                  │ Deterministic Scoring     │
                                  │ Alternative B Wins (89)   │
                                  └─────────────┬─────────────┘
                                                │
                                                ▼
                                  ┌───────────────────────────┐
                                  │  PROVEN BETTER (+21 Gain) │
                                  │  Side-by-Side Audit Proof │
                                  └───────────────────────────┘
```

---

## 6. The 3 Specialized Agents

1. **Context Agent (Agent 1)**: Converts user occasion, dress code, and goals into structured multi-dimensional vectors (`professional: 0.90`, `approachable: 0.85`, `confidence: 0.70`).
2. **Visual Decision Agent (Agent 2)**: Analyzes simulated VTO visual traits against user intent, detects dimensional trade-offs, and isolates the primary bottleneck (*"Silhouette is highly structured. This strengthens authority but reduces approachability"*).
3. **Counterfactual Agent (Agent 3)**: Formulates an optimization hypothesis (*"Preserve formal authority while reducing silhouette rigidity"*), searches candidate garments holding invariant properties constant (formal black palette, executive suitability), re-simulates candidate try-ons via YouCam, and proves a +21 point improvement.

---

## 7. Deterministic Scoring Engine

CounterLook uses deterministic scoring in application code (avoiding arbitrary score generation):

$$\text{Final Score} = 0.40 \times \text{Goal Alignment} + 0.30 \times \text{Occasion Alignment} + 0.20 \times \text{Style Coherence} + 0.10 \times \text{Preference Alignment}$$

- **Baseline Look (Structured Black Blazer)**:
  - Professional: 91 | Approachable: 62 | Visual Decision Score: **68 / 100**
- **Counterfactual Alternative B (Soft-Tailored Fluid Blazer)**:
  - Professional: 90 | Approachable: 86 | Visual Decision Score: **89 / 100** (**+21 Improvement**)

*Note: Visual Decision Scores are AI-derived product heuristics based on parameter weights, not clinical or psychological measurements.*

---

## 8. Technology Stack

- **Frontend**: Next.js / React 19, TypeScript, Tailwind CSS, Lucide React, Canvas Confetti.
- **Backend**: FastAPI (Python 3.11), Pydantic v2, Uvicorn, SQLite, Pillow.
- **Visual Simulation Engine**: YouCam Apparel Virtual Try-On API (with zero-latency cached demo fallback).

---

## 9. Quickstart & Installation

### Prerequisites
- Python 3.10+
- Node.js 18+

### Step 1: Install Dependencies
```bash
# In apps/counterlook:
npm install

# Backend dependencies:
pip install fastapi uvicorn httpx pydantic pillow
```

### Step 2: Configure Environment (Optional)
```bash
cp .env.example .env
# Edit .env with your YOUCAM_API_KEY if testing live cloud endpoints
```

### Step 3: Run Demo
**Windows**:
```bat
run_demo.bat
```

**macOS/Linux**:
```bash
chmod +x run_demo.sh
./run_demo.sh
```

Or start manually:
```bash
# Terminal 1: Backend
cd backend && python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload

# Terminal 2: Frontend
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

---

## 10. The 90-Second Demo Video Script

- **0–10 sec**: *"Most virtual try-ons ask: Does it look good? CounterLook asks: What should I change before I buy?"*
- **10–25 sec**: Select *Job Interview* + *Professional & Approachable* + *Structured Black Blazer*.
- **25–40 sec**: Click **"SIMULATE MY LOOK"**. Observe baseline VTO render and Visual Decision Score of **68 / 100**.
- **40–50 sec**: AI Diagnosis highlights primary friction: strong authority (91), but approachability penalty (62) due to rigid shoulder structure.
- **50–65 sec**: Click **"RUN COUNTERFACTUAL"**. System hypothesizes softening silhouette while preserving formal palette. Evaluates 3 candidate cuts.
- **65–80 sec**: Alternative B wins with **89 / 100 (+21 Improvement)**.
- **80–95 sec**: Side-by-side comparative try-on proof: CHANGED (Silhouette) vs PRESERVED (Formality & Color).
- **95–105 sec**: *"CounterLook doesn't just recommend a product. It runs a visual counterfactual, changes the weak point, and proves the better choice."*

---

## License
MIT © 2026 CounterLook Team
