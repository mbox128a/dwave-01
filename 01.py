import os
# 1. REMOVE: from dwave.system import EmbeddingComposite, DWaveSampler
# 2. ADD: Import the classical local simulator sampler
from dwave.samplers import SimulatedAnnealingSampler

def run_local_simulation():
    # Keep your math problem EXACTLY the same
    linear_biases = {0: -1.0, 1: 1.0}
    quadratic_couplers = {(0, 1): 2.0}

    print("💻 Initializing classical Simulated Annealing simulator on your CPU...")
    
    # 3. SWAP THIS LINE: Replace EmbeddingComposite(DWaveSampler()) with your local simulator
    sampler = SimulatedAnnealingSampler()
    
    print("🏃 Running simulation sweeps locally...")
    
    # Keep the execution sample line exactly the same
    response = sampler.sample_ising(linear_biases, quadratic_couplers, num_reads=100)

    print("\n" + "="*40)
    print("       LOCAL SIMULATOR OUTPUT         ")
    print("="*40)
    print(response)
    print("="*40)
    
    # Note: Because it runs on a CPU, response.info['timing'] will not contain QPU hardware stats

if __name__ == "__main__":
    run_local_simulation()

