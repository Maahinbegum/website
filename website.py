import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Page title
st.title("RC Circuit: Growth and Decay of Voltage")

# Sidebar inputs
st.sidebar.header("Input Parameters")
v0 = st.sidebar.number_input("Initial Voltage (V₀)", value=5.0)
r = st.sidebar.number_input("Resistance (R in ohms)", value=1000.0)
c = st.sidebar.number_input("Capacitance (C in farads)", value=0.001)
t = st.sidebar.number_input("Specific Time (t in seconds)", value=0.002)

# Calculate time constant
time_constant = r * c
st.write(f"### Time Constant (τ = RC) = {time_constant:.4f} seconds")

# Calculate growth and decay
growth = v0 * (1 - np.exp(-t / time_constant))
decay = v0 * np.exp(-t / time_constant)

st.write(f"At **t = {t} s**:")
st.write(f"- Growth (Charging Voltage): **{growth:.4f} V**")
st.write(f"- Decay (Discharging Voltage): **{decay:.4f} V**")

# Generate data for the full curves
t_array = np.linspace(0, 5 * time_constant, 500)
growth_array = v0 * (1 - np.exp(-t_array / time_constant))
decay_array = v0 * np.exp(-t_array / time_constant)

# Plot
fig, ax = plt.subplots()
ax.plot(t_array, growth_array, label="Growth (Charging)", color='green')
ax.plot(t_array, decay_array, label="Decay (Discharging)", color='red')

# Mark selected point
ax.scatter(t, growth, color='green', label=f"t={t}s (Growth)")
ax.scatter(t, decay, color='red', label=f"t={t}s (Decay)")

ax.set_xlabel("Time (s)")
ax.set_ylabel("Voltage (V)")
ax.set_title("RC Circuit: Voltage Growth and Decay")
ax.grid(True)
ax.legend()

st.pyplot(fig)
