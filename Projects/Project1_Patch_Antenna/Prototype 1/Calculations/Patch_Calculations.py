"""
Rectangular Microstrip Patch Antenna Calculator
Analytical patch dimensions and inset feed matching.
"""

import math

c = 299_792_458  # Speed of light (m/s)
er = 4.65        # Relative permittivity
h = 1.524e-3     # Dielectric thickness (m)
tan_d = 0.014    # Dielectric loss tangent
Z0 = 50         # Target feed impedance (Ohms)
gap = 0.5e-3    # Inset clearance on each side (m)
f0 = 1.5e9      # Target resonant frequency (Hz)
board_L = 80e-3 # Board length (m)

# Patch calculations
W = (c / (2 * f0)) * math.sqrt(2 / (er + 1))  # Patch width
er_eff = (er + 1) / 2 + (er - 1) / 2 * (1 + 12 * h / W)**(-0.5)  # Effective permittivity
delta_L = 0.412 * h * ((er_eff + 0.3) * (W / h + 0.264)) / ((er_eff - 0.258) * (W / h + 0.8))  # Fringing extension
L_eff = c / (2 * f0 * math.sqrt(er_eff))  # Effective resonant length
L = L_eff - 2 * delta_L  # Physical patch length


# Feed calculations
def microstrip_Z(w):
    u = w / h  # Width-to-height ratio
    ee = (er + 1) / 2 + (er - 1) / 2 * (1 + 12 / u)**(-0.5)  # Feed effective permittivity
    if u <= 1:
        return 60 / math.sqrt(ee) * math.log(8 / u + u / 4)
    return 120 * math.pi / (math.sqrt(ee) * (u + 1.393 + 0.667 * math.log(u + 1.444)))
lo, hi = 0.01 * h, 100 * h  # Feed width search bounds
for _ in range(60):
    W_feed = (lo + hi) / 2  # Trial feed width
    if microstrip_Z(W_feed) > Z0:
        lo = W_feed
    else:
        hi = W_feed
R_edge = 90 * (er**2 / (er - 1)) * (L / W)**2  # Estimated patch edge resistance
y0 = (L / math.pi) * math.acos(math.sqrt(Z0 / R_edge))  # Inset depth
W_notch = W_feed + 2 * gap  # Total notch width
L_feed = (board_L - L) / 2 + y0  # Feed length from board edge


# Results

print(f"Target Frequency:       {f0 / 1e9:.3f} GHz")
print(f"Effective Permittivity: {er_eff:.4f}")
print(f"Length Extension:       {delta_L * 1e3:.3f} mm")
print(f"Effective Length:       {L_eff * 1e3:.3f} mm")
print(f"Patch Width:            {W * 1e3:.3f} mm")
print(f"Patch Length:           {L * 1e3:.3f} mm")
print(f"Feed Impedance:         {microstrip_Z(W_feed):.3f} Ohms")
print(f"Patch Edge Resistance:  {R_edge:.3f} Ohms")
print(f"Feed Width:             {W_feed * 1e3:.3f} mm")
print(f"Inset Depth:            {y0 * 1e3:.3f} mm")
print(f"Inset Gap:              {gap * 1e3:.3f} mm")
print(f"Notch Width:            {W_notch * 1e3:.3f} mm")
print(f"Feed Length:            {L_feed * 1e3:.3f} mm")