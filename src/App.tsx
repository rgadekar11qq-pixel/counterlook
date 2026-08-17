import React, { useState, useEffect } from 'react';
import { UserContext, CatalogProduct, SimulationResult, CounterfactualResult } from './types';
import { 
  fetchCatalogProducts, runSimulateApi, runCounterfactualApi, 
  FALLBACK_PRODUCTS 
} from './api/client';
import { TopNav } from './components/TopNav';
import { Screen1Intent } from './components/Screen1Intent';
import { Screen2Lab } from './components/Screen2Lab';
import { Screen3Proof } from './components/Screen3Proof';

export const App: React.FC = () => {
  const [currentScreen, setCurrentScreen] = useState<1 | 2 | 3>(1);
  const [products, setProducts] = useState<CatalogProduct[]>(FALLBACK_PRODUCTS);
  const [selectedProductId, setSelectedProductId] = useState<string>('prod_black_structured_blazer');
  
  // Default Demo Context: Job Interview (Professional 90, Approachable 85)
  const [context, setContext] = useState<UserContext>({
    occasion: 'job_interview',
    occasion_label: 'Job Interview',
    occasion_description: 'Job Interview — Professional & Approachable',
    goals: {
      professional: 0.90,
      approachable: 0.85,
      confidence: 0.70,
      creativity: 0.35,
      minimal: 0.60
    },
    user_model_id: 'demo_user',
    user_model_name: 'Demo User',
    user_photo_url: '/static/models/model_sarah.png'
  });

  const [simulation, setSimulation] = useState<SimulationResult | null>(null);
  const [counterfactual, setCounterfactual] = useState<CounterfactualResult | null>(null);
  
  const [isSimulating, setIsSimulating] = useState<boolean>(false);
  const [isRunningCounterfactual, setIsRunningCounterfactual] = useState<boolean>(false);

  // Fetch catalog on mount
  useEffect(() => {
    fetchCatalogProducts().then(prods => {
      if (prods && prods.length > 0) setProducts(prods);
    });
  }, []);

  const handleUpdateContext = (updated: Partial<UserContext>) => {
    setContext(prev => ({ ...prev, ...updated }));
  };

  // Step 1 -> Step 2: Run Baseline Simulation
  const handleStartSimulation = async () => {
    setIsSimulating(true);
    try {
      const result = await runSimulateApi(context, selectedProductId);
      setSimulation(result);
      setCounterfactual(null); // Fresh baseline
      setCurrentScreen(2);
    } catch (err) {
      console.error('Simulation error', err);
    } finally {
      setIsSimulating(false);
    }
  };

  // Step 2: Execute Counterfactual Agent Loop
  const handleRunCounterfactual = async () => {
    if (!simulation) return;
    setIsRunningCounterfactual(true);

    try {
      // Small natural pacing pause for visual state transition
      await new Promise(r => setTimeout(r, 800));
      const cfResult = await runCounterfactualApi(
        context,
        simulation.product.id,
        simulation.total_score
      );
      setCounterfactual(cfResult);
    } catch (err) {
      console.error('Counterfactual error', err);
    } finally {
      setIsRunningCounterfactual(false);
    }
  };

  // Reset entire application to pristine initial demo state
  const handleReset = () => {
    setCurrentScreen(1);
    setSelectedProductId('prod_black_structured_blazer');
    setContext({
      occasion: 'job_interview',
      occasion_label: 'Job Interview',
      occasion_description: 'Job Interview — Professional & Approachable',
      goals: {
        professional: 0.90,
        approachable: 0.85,
        confidence: 0.70,
        creativity: 0.35,
        minimal: 0.60
      },
      user_model_id: 'demo_user',
      user_model_name: 'Demo User',
      user_photo_url: '/static/models/model_sarah.png'
    });
    setSimulation(null);
    setCounterfactual(null);
    setIsSimulating(false);
    setIsRunningCounterfactual(false);
  };

  return (
    <div className="min-h-screen bg-[#0A0B0E] text-slate-100 flex flex-col selection:bg-champagne/30">
      
      {/* Editorial Top Bar */}
      <TopNav
        currentScreen={currentScreen}
        onNavigate={(screen) => setCurrentScreen(screen)}
        onReset={handleReset}
        isSimulating={isSimulating || isRunningCounterfactual}
      />

      {/* Main Content Area */}
      <main className="flex-1 pb-16">
        {currentScreen === 1 && (
          <Screen1Intent
            context={context}
            onUpdateContext={handleUpdateContext}
            products={products}
            selectedProductId={selectedProductId}
            onSelectProduct={setSelectedProductId}
            onStartSimulation={handleStartSimulation}
            isSimulating={isSimulating}
          />
        )}

        {currentScreen === 2 && simulation && (
          <Screen2Lab
            simulation={simulation}
            counterfactual={counterfactual}
            isRunningCounterfactual={isRunningCounterfactual}
            onRunCounterfactual={handleRunCounterfactual}
            onProceedToProof={() => setCurrentScreen(3)}
          />
        )}

        {currentScreen === 3 && simulation && counterfactual && (
          <Screen3Proof
            simulation={simulation}
            counterfactual={counterfactual}
            onChooseLook={() => alert(`Look selected! "${counterfactual.winning_candidate.product.name}" saved to your styling dossier.`)}
            onCompareAgain={() => setCurrentScreen(2)}
            onReset={handleReset}
          />
        )}
      </main>

      {/* Luxury Minimalist Footer */}
      <footer className="border-t border-white/[0.06] py-6 px-6 bg-[#08090C] text-center text-xs font-mono text-slate-500">
        <div className="max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-3">
          <div className="flex items-center gap-2 text-slate-400">
            <span className="font-bold text-white">CounterLook</span>
            <span>•</span>
            <span>Agentic Counterfactual Visual Simulation</span>
          </div>
          <div>
            Powered by <strong className="text-champagne font-semibold">YouCam Apparel Virtual Try-On</strong>
          </div>
        </div>
      </footer>

    </div>
  );
};
