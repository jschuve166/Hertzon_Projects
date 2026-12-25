"""
# The Initial Patch Calculations Suggest a Resonant Frequency Lower than 1.5 G
# These calculations are to adjust patch length to mitigate that.
"""
# ----------------------------------------------------------------------
# Physics-Based Patch Resonant Frequency Tuning
# ----------------------------------------------------------------------
# A rectangular microstrip patch operating in its fundamental TM10 mode
# behaves approximately as a half-wavelength resonator.
#
# The effective patch length is:
#
#     L_eff = L + 2 * delta_L
#
# where L is the physical patch length and delta_L accounts for the
# fringing electric fields extending beyond each radiating edge.
#
# The resonant frequency is therefore approximated by:
#
#     f_r = c / (2 * L_eff * sqrt(epsilon_eff))
#
# Assuming the substrate properties, patch width, and fringing extension
# remain constant, resonant frequency is inversely proportional to
# effective patch length.
#
# Comparing the existing and proposed antenna designs:
#
#     f_old * L_eff_old = f_target * L_eff_new
#
# Substituting the effective length expressions:
#
#     f_old * (L_old + 2 * delta_L)
#         = f_target * (L_new + 2 * delta_L)
#
# Rearranging to solve for the required physical patch length:
#
#     L_new = (L_old + 2 * delta_L) * (f_old / f_target)
#             - 2 * delta_L
# Current antenna dimensions (mm)
L_old = 46.122
delta_L = 0.702
# Frequencies (GHz)
f_simulated = 1.490
f_target = 1.500
L_eff_old = L_old + 2 * delta_L     # Calculate current effective length
L_eff_new = L_eff_old * (f_simulated / f_target)  # Calculate required effective length
L_new = L_eff_new - 2 * delta_L  # Calculate new physical patch length
L_adjustment = L_new - L_old  # Calculate required adjustment

# Display frequency tuning results
print("\n--- Patch Frequency Tuning ---")
print(f"Simulated Frequency:      {f_simulated:.3f} GHz")
print(f"Target Frequency:         {f_target:.3f} GHz")
print(f"Required Frequency Shift: {(f_target - f_simulated)*1000:+.3f} MHz")
print(f"Original Patch Length:    {L_old:.3f} mm")
print(f"Fringing Extension:       {delta_L:.3f} mm")
print(f"Original Effective Length:{L_eff_old:.3f} mm")
print(f"New Effective Length:     {L_eff_new:.3f} mm")
print(f"New Patch Length:         {L_new:.3f} mm")
print(f"Patch Length Adjustment:  {L_adjustment:+.3f} mm")
print(f"Percentage Length Change: {(L_adjustment/L_old)*100:+.3f}%")