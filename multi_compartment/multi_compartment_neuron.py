"""
multi_compartment_neuron.py

Simulates a neuron with two compartments: soma and dendrite.
Demonstrates passive and active properties, voltage propagation, and
current injection at the dendrite.

Shows how geometry and channel densities affect membrane potential.
"""

from neuron import h
import matplotlib.pyplot as plt

# Create soma section
soma = h.Section(name='soma')
soma.L = 20
soma.diam = 20
soma.insert('hh')  # Hodgkin-Huxley channels in soma

# Create dendrite section
dend = h.Section(name='dend')
dend.L = 200
dend.diam = 2
dend.nseg = 10  # divide dendrite into 10 segments for accuracy
dend.insert('pas')  # passive channels for dendrite

# Connect dendrite to soma
dend.connect(soma(1))

# Adjust passive properties for dendrite
for seg in dend:
    seg.pas.g = 0.001  # Passive conductance (S/cm2)
    seg.pas.e = -65    # Resting potential (mV)

# Stimulate dendrite at 0.5 (middle)
stim = h.IClamp(dend(0.5))
stim.delay = 5
stim.dur = 2
stim.amp = 0.05  # smaller current, dendrite stimulus

# Record time
t_vec = h.Vector().record(h._ref_t)

# Record voltage at soma(0.5) and dendrite(0.5)
v_soma = h.Vector().record(soma(0.5)._ref_v)
v_dend = h.Vector().record(dend(0.5)._ref_v)

# Initialize and run simulation
h('tstop = 40')      # Set stop time in hoc language
h.finitialize(-65)   # Initialize voltage

while h.t < 40:      # Loop until 40 ms
    h.fadvance()     # Advance one step

plt.figure(figsize=(8,5))
plt.plot(t_vec, v_soma, label='Soma (active HH channels)')
plt.plot(t_vec, v_dend, label='Dendrite (passive)')
plt.title('Multi-compartment Neuron: Soma and Dendrite Voltage')
plt.xlabel('Time (ms)')
plt.ylabel('Membrane Potential (mV)')
plt.legend()
plt.grid(True)

plt.savefig('./plots/multi_compartment_voltage.png')
print("Simulation complete. Plot saved to './plots/multi_compartment_voltage.png'.")
plt.close()
