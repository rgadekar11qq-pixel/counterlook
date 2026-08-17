# CounterLook — 90-Second Demo Video Guide & Voiceover Script

This guide provides the exact timestamped narration and screen actions for presenting CounterLook.

A generated 1080p demo walkthrough video has been rendered and saved directly to:  
`apps/counterlook/counterlook_demo.mp4`

---

## 🎬 90-Second Hackathon Demo Script

| Timestamp | Visual Screen | Voiceover / Narration Script |
|---|---|---|
| **0:00 – 0:08** | **Intro Title Card** | *"Most virtual try-on tools ask a single superficial question: 'Does this outfit look good?' But CounterLook asks the real question: 'What should I change before I buy?'"* |
| **0:08 – 0:20** | **Screen 1: Intent & Garment** | *"Let's take a common high-stakes scenario: preparing for an executive job interview. Our user wants to project authority and professionalism, but also interpersonal approachability. We start with a classic structured black blazer."* |
| **0:20 – 0:35** | **Screen 2: Baseline Simulation** | *"We click 'Simulate My Look'. YouCam Apparel Virtual Try-On renders the garment on the user, and our Decision Agent evaluates the visual output. The baseline Visual Decision Score is 68 out of 100."* |
| **0:35 – 0:48** | **Screen 2: AI Diagnosis** | *"The AI identifies the friction immediately: While authority is high at 91, approachability drops to 62. The rigid padded shoulder silhouette acts as an interpersonal barrier. This is the exact trade-off shoppers can't spot on flat product pages."* |
| **0:48 – 0:65** | **Screen 2: Counterfactual Loop** | *"Now we run CounterLook's core engine: 'RUN COUNTERFACTUAL'. The agent formulates a precise hypothesis: 'Preserve formal authority while reducing silhouette rigidity.' It searches the catalog and evaluates three candidate cuts through parallel YouCam try-on passes."* |
| **0:65 – 0:80** | **Screen 2: Candidate Results** | *"Candidate A in navy is approachable but loses necessary formal gravitas. Candidate C in charcoal is a decent middle ground. But Candidate B—a soft-tailored fluid wool blazer—wins with a score of 89 out of 100: a +21 point improvement!"* |
| **0:80 – 0:95** | **Screen 3: Proven Better** | *"On our final decision screen, the proof is side-by-side: The formal black palette and interview suitability are preserved 100%, while softening the shoulder silhouette surges approachability by +24 points."* |
| **0:95 – 1:05** | **Closing Punchline** | *"CounterLook doesn't just recommend a product. It runs a visual counterfactual, changes the weak point, and proves the better choice. Powered by YouCam Virtual Try-On."* |

---

## 🏆 Key Talking Points for Judges

1. **Why YouCam is Indispensable**: YouCam is the empirical simulation engine. Without YouCam's visual try-on rendering, the AI cannot generate the visual evidence needed to diagnose trade-offs or test counterfactuals.
2. **Deterministic Evaluation**: Scores are computed through a transparent weighted arithmetic formula (Goal Alignment, Occasion Alignment, Style Coherence, Preference Alignment) rather than arbitrary LLM hallucination.
3. **Agentic Counterfactual Reasoning**: The agent performs an optimization loop: `Understand → Simulate → Diagnose → Intervene → Re-simulate → Prove`.
