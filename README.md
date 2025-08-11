# NEURON Modeling

This repository contains Python scripts for simulating neuron models using the NEURON simulation environment. The projects demonstrate single-compartment neurons, multi-compartment neurons, and simple neural networks.

### Folder Structure

neuron-modeling/ 
│
├── README.md
├── requirements.txt
├── single_compartment/
│   └── single_neuron.py
├── multi_compartment/
│   └── multi_compartment_neuron.py
├── network_model/
│   └── simple_network.py
└── plots/
    └── (saved plots images)


---

### Installation

NEURON is often installed separately from Python packages and may require special setup.

For Windows users, it is highly recommended to use Windows Subsystem for Linux (WSL) to install and run NEURON smoothly.

WSL provides a Linux-like environment which avoids common Windows compatibility issues with NEURON.

### 1. Create and activate Python environment

```bash
python -m venv neuron_env
source neuron_env/bin/activate   

pip install -r requirements.txt
```

## Running the Simulations

### Single-compartment neuron
```
python single_compartment/single_neuron.py
```
- Creates a spherical soma (20 µm diameter)  
- Inserts Hodgkin-Huxley channels for voltage-gated Na⁺ and K⁺ currents  
- Injects a brief (1 ms) current clamp stimulus of 0.1 nA  
- Records membrane potential and plots the resulting action potential  

### Plot Explanation

The plot shows how the membrane potential of a single neuron changes over time during an action potential.

- **X-axis:** Time (milliseconds)  
- **Y-axis:** Membrane potential (millivolts)  

The neuron starts at resting potential (~ -65 mV). At about 5–10 ms, the voltage rapidly spikes above 0 mV — the neuron fires an **action potential**. Following the spike, the voltage dips below resting level briefly (hyperpolarization) before returning to rest.

### Multi-compartment neuron
```
python multi_compartment/multi_compartment_neuron.py
```
This script models a neuron with two compartments: soma and dendrite.

- **Soma:**  
  - Diameter 20 µm, length 20 µm  
  - Contains Hodgkin-Huxley channels to generate spikes  

- **Dendrite:**  
  - Diameter 2 µm, length 200 µm  
  - Divided into 10 segments to simulate cable properties  
  - Passive membrane properties (leak channels)  

- **Current clamp stimulus:**  
  - Applied to the middle of the dendrite (location 0.5)  
  - Smaller amplitude and longer duration current injection  

- **Recording:**  
  - Membrane potential recorded at soma and dendrite centers  
  - Shows how the dendritic stimulus propagates to the soma  

### Plot Explanation

This plot shows membrane potential changes in different compartments over time.

- Each line represents voltage at a different location (soma, dendrite).  
- You can observe the action potential initiating at the soma and spreading into dendrite compartments with some delay and attenuation, demonstrating how signals propagate within a neuron’s complex structure.

### Simple network of 3 neurons
```
python network_model/simple_network.py
```
This script simulates a simple network of 3 connected neurons.

- Each neuron is a single compartment with Hodgkin-Huxley channels.  
- Neurons connected sequentially with excitatory synapses.  
- Current clamp stimulus applied to neuron 0 initiates spiking.  
- Membrane potentials recorded and spike times detected.  
- Demonstrates synaptic transmission and spike propagation in a small network.  

### Plot Explanation
This plot shows the membrane potentials of three neurons in the network over time.

- Each colored line corresponds to one neuron.
- The neurons fire action potentials sequentially with slight delays, illustrating communication through synaptic connections in a network.

