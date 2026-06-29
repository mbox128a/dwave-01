import os
import dwave.inspector
from dwave.system import EmbeddingComposite, DWaveSampler

def run_quantum_test():
    # ---------------------------------------------------------
    # 1. Define the Math Problem (QUBO Format)
    # ---------------------------------------------------------
    # Problem definition: We have two variables: 0 (Alice) and 1 (Bob).
    # We want them to choose opposite binary states (0 and 1).
    
    # Biases (h_i): Individual preferences for the qubits.
    # A negative value encourages the qubit to become a 1.
    linear_biases = {0: -1.0, 1: 1.0}

    # Coupling weights (J_ij): Interactions between qubits.
    # A positive value penalizes the system if BOTH qubits choose the same value.
    quadratic_couplers = {(0, 1): 2.0}

    print("⚡ Connecting to D-Wave Leap Cloud Server...")
    
    # ---------------------------------------------------------
    # 2. Initialize the Hardware Sampler
    # ---------------------------------------------------------
    # DWaveSampler() finds an online physical QPU (like the 5,000-qubit Advantage).
    # EmbeddingComposite() automatically maps our abstract math problem 
    # onto the actual physical layout grid (Zephyr/Pegasus topology) of the chip.
    try:
        sampler = EmbeddingComposite(DWaveSampler())
        print(f"✅ Successfully linked to QPU: {sampler.properties.get('child_properties', {}).get('client', 'Advantage System')}")
    except Exception as e:
        print("❌ Connection Failed! Did you run 'dwave config create' in your terminal?")
        print(f"Error details: {e}")
        return

    print("🚀 Submitting problem to the live quantum chip queue...")
    
    # ---------------------------------------------------------
    # 3. Sample the Hardware
    # ---------------------------------------------------------
    # We request 100 fast runs (reads) from the physical chip.
    # Each individual read takes only microseconds to complete.
    response = sampler.sample_ising(linear_biases, quadratic_couplers, num_reads=100)

    # ---------------------------------------------------------
    # 4. Display Results and Fast Performance Metrics
    # ---------------------------------------------------------
    print("\n" + "="*40)
    print("       QUANTUM PROCESSOR OUTPUT       ")
    print("="*40)
    print(response)
    print("="*40)
    
    # Extract the precise hardware timer data from the server response metadata
    timing = response.info.get('timing', {})
    if timing:
        print("\n⏱️  Hardware Timing Performance:")
        print(f" • Total QPU Access Time  : {timing.get('qpu_access_time', 0) / 1000:.2f} milliseconds")
        print(f" • Active Annealing Time  : {timing.get('qpu_anneal_time_per_sample', 0):.2f} microseconds per read")
        print(f" • Readout Register Time  : {timing.get('qpu_readout_time_per_sample', 0):.2f} microseconds per read")
    
    # ---------------------------------------------------------
    # 5. Launch the Visual Inspector Tool
    # ---------------------------------------------------------
    print("\n🌐 Opening local browser to inspect the physical qubits...")
    dwave.inspector.show(response)

if __name__ == "__main__":
    run_quantum_test()

