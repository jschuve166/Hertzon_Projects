import numpy as np

# ----------------------------------------------------------------------
# Physics-Based Patch Impedance Tuning
# ----------------------------------------------------------------------
# The impedance measured at the simulation port is transformed by
# the microstrip feedline between the port and the patch junction.
#
# First, de-embed the transmission line to estimate the impedance
# directly at the patch feed junction.
#
# Next, use the cosine-squared inset resistance model:
#
#     R_in = R_edge * cos(pi * y / L)^2
#
# to calculate the required inset depth for a 50 Ohm load.
#
# Finally, transform the predicted load impedance back through
# the modified feedline to estimate the new port impedance.
#
# Assumptions:
#   - Lossless, uniform microstrip feedline.
#   - Constant effective permittivity.
#   - Constant patch resonant length.
#   - Cosine-squared inset resistance relationship.
#   - Patch reactance remains approximately constant.
# ----------------------------------------------------------------------

# Constants
c = 299792458

# Operating frequency
f = 1.5e9

# Substrate properties
er = 4.65
h = 1.524e-3

# Patch V3 dimensions (meters)
L = 45.805e-3
W_feed = 2.815e-3
L_feed = 34.042e-3
y_old = 17.103e-3

# Impedance values (Ohms)
Z0 = 50.0
Z_port = 64.0 - 12.0j
R_target = 50.0

# Effective permittivity of the microstrip feedline
er_eff = (er + 1) / 2 + (er - 1) / 2 * (
    1 + 12 * h / W_feed
)**(-0.5)

# Guided wavelength
lambda_g = c / (f * np.sqrt(er_eff))

# Phase constant (rad/m)
beta = 2 * np.pi / lambda_g

# Feedline electrical length (radians)
theta = beta * L_feed

# De-embed the feedline to obtain patch junction impedance
Z_load = Z0 * (
    Z_port - 1j * Z0 * np.tan(theta)
) / (
    Z0 - 1j * Z_port * np.tan(theta)
)

# Extract load resistance and reactance
R_load = Z_load.real
X_load = Z_load.imag

# Estimate patch edge resistance
R_edge = R_load / np.cos(np.pi * y_old / L)**2

# Predict new inset depth
y_new = L / np.pi * np.arccos(
    np.sqrt(R_target / R_edge)
)

# Calculate required inset adjustment
y_adjustment = y_new - y_old

# Update feedline length based on new inset depth
L_feed_new = L_feed + y_adjustment

# Predict new patch junction impedance
# Assume reactance remains constant for this approximation
Z_load_new = R_target + 1j * X_load

# Transform the new load impedance back to the port
Z_port_new = Z0 * (
    Z_load_new + 1j * Z0 * np.tan(beta * L_feed_new)
) / (
    Z0 + 1j * Z_load_new * np.tan(beta * L_feed_new)
)

# Calculate reflection coefficients
gamma_old = (Z_port - Z0) / (Z_port + Z0)
gamma_new = (Z_port_new - Z0) / (Z_port_new + Z0)

# Calculate S11 in dB
S11_old = 20 * np.log10(abs(gamma_old))
S11_new = 20 * np.log10(abs(gamma_new))

# Display results
print("\n--- Microstrip Feedline ---")
print(f"Effective Permittivity: {er_eff:.4f}")
print(f"Guided Wavelength:      {lambda_g*1000:.3f} mm")
print(f"Phase Constant:         {beta:.3f} rad/m")
print(f"Electrical Length:      {np.degrees(theta):.3f} deg")

print("\n--- Impedance De-Embedding ---")
print(f"Port Impedance:         {Z_port:.3f} Ohms")
print(f"Patch Junction Z:       {Z_load:.3f} Ohms")
print(f"Estimated Edge R:       {R_edge:.3f} Ohms")

print("\n--- Inset Feed Tuning ---")
print(f"Original Inset Depth:   {y_old*1000:.3f} mm")
print(f"New Inset Depth:        {y_new*1000:.3f} mm")
print(f"Inset Adjustment:       {y_adjustment*1000:+.3f} mm")
print(f"Original Feed Length:   {L_feed*1000:.3f} mm")
print(f"New Feed Length:        {L_feed_new*1000:.3f} mm")

print("\n--- Predicted Performance ---")
print(f"Original Port Z:        {Z_port:.3f} Ohms")
print(f"Predicted Port Z:       {Z_port_new:.3f} Ohms")
print(f"Original S11:           {S11_old:.3f} dB")
print(f"Predicted S11:          {S11_new:.3f} dB")