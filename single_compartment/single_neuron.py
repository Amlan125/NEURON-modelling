"""
single_neuron.py

Simulates a single compartment neuron using Hodgkin-Huxley channels.
Applies a brief current clamp stimulus and records the membrane potential.
Plots the resulting action potential.

This script demonstrates basic usage of NEURON's Python interface.
"""

from neuron import h
import matplotlib.pyplot as plt

# Create a single compartment named 'soma'
soma = h.Section(name='soma')
soma.L = 20  # Length in microns
soma.diam = 20  # Diameter in microns

# Insert Hodgkin-Huxley channels to simulate action potential generation
soma.insert('hh')

# Set up a current clamp stimulus at the center of the soma
stim = h.IClamp(soma(0.5))
stim.delay = 5    # ms before stimulus starts
stim.dur = 1      # duration of stimulus in ms
stim.amp = 0.1    # amplitude in nA

# Set up vectors to record time and membrane potential
t_vec = h.Vector().record(h._ref_t)          # Time vector (ms)
v_vec = h.Vector().record(soma(0.5)._ref_v)  # Membrane voltage vector (mV)

h('tstop = 40')      # Set stop time in hoc language
h.finitialize(-65)   # Initialize voltage

while h.t < 40:      # Loop until 40 ms
    h.fadvance()     # Advance one step



# Plot the membrane potential over time
plt.figure(figsize=(8,4))
plt.plot(t_vec, v_vec, label='Membrane Potential (mV)')
plt.title('Single Compartment Neuron Action Potential')
plt.xlabel('Time (ms)')
plt.ylabel('Voltage (mV)')
plt.legend()
plt.grid(True)
plt.savefig('./plots/single_neuron_action_potential.png')
print("Simulation complete. Plot saved to './plots/single_neuron_action_potential.png'.")
plt.close()
