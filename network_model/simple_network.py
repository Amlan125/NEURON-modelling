"""
simple_network.py

Simulates a small network of 3 connected neurons.
Each neuron is a single compartment with Hodgkin-Huxley channels.
Neurons are connected with excitatory synapses using NetCon objects.
Current clamp stimulates the first neuron.
Records spike times and membrane potentials.
"""

from neuron import h
import matplotlib.pyplot as plt

# Create 3 neurons (single compartment each)
neurons = []
for i in range(3):
    sec = h.Section(name=f'neuron_{i}')
    sec.L = 20
    sec.diam = 20
    sec.insert('hh')
    neurons.append(sec)

# Current clamp to neuron 0
stim = h.IClamp(neurons[0](0.5))
stim.delay = 5
stim.dur = 1
stim.amp = 0.1

# Create synapses on neuron 1 and neuron 2
syn1 = h.ExpSyn(neurons[1](0.5))
syn2 = h.ExpSyn(neurons[2](0.5))

# Set synaptic parameters
syn1.tau = 2    # decay time constant (ms)
syn1.e = 0      # reversal potential (mV, excitatory)
syn2.tau = 2
syn2.e = 0

# Create NetCon objects to connect spikes from neuron 0 to neuron 1 and from neuron 1 to neuron 2
netcon1 = h.NetCon(neurons[0](0.5)._ref_v, syn1, sec=neurons[0])
netcon1.threshold = 0  # Spike threshold (mV)
netcon1.weight[0] = 0.05  # Synaptic weight

netcon2 = h.NetCon(neurons[1](0.5)._ref_v, syn2, sec=neurons[1])
netcon2.threshold = 0
netcon2.weight[0] = 0.05

# Record time and voltages
t_vec = h.Vector().record(h._ref_t)
v0 = h.Vector().record(neurons[0](0.5)._ref_v)
v1 = h.Vector().record(neurons[1](0.5)._ref_v)
v2 = h.Vector().record(neurons[2](0.5)._ref_v)

# Record spike times for neuron 0 and neuron 1
spike_times_0 = h.Vector()
spike_detector_0 = h.NetCon(neurons[0](0.5)._ref_v, None, sec=neurons[0])
spike_detector_0.threshold = 0
spike_detector_0.record(spike_times_0)

spike_times_1 = h.Vector()
spike_detector_1 = h.NetCon(neurons[1](0.5)._ref_v, None, sec=neurons[1])
spike_detector_1.threshold = 0
spike_detector_1.record(spike_times_1)

# Initialize and run simulation
h('tstop = 40')      # Set stop time in hoc language
h.finitialize(-65)   # Initialize voltage

while h.t < 40:      # Loop until 40 ms
    h.fadvance()     # Advance one step


plt.figure(figsize=(10,6))
plt.plot(t_vec, v0, label='Neuron 0')
plt.plot(t_vec, v1, label='Neuron 1')
plt.plot(t_vec, v2, label='Neuron 2')
plt.title('Simple Network: Membrane Potentials')
plt.xlabel('Time (ms)')
plt.ylabel('Voltage (mV)')
plt.legend()
plt.grid(True)
plt.savefig('./plots/simple_network_voltage.png')
plt.close()

print("Neuron 0 spike times (ms):", list(spike_times_0))
print("Neuron 1 spike times (ms):", list(spike_times_1))
print("Simulation complete. Plot saved to './plots/simple_network_voltage.png'.")
