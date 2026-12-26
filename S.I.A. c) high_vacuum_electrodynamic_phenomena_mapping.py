import numpy as np 
import matplotlib.pyplot as plt 

# ============================================================================= 
# THEORETICAL PARAMETRIZATION OF THE HIGH VACUUM EXPERIMENT 
# ============================================================================= 
V_electrode = 50000 # Applied voltage (50 kV) 
beta = 16317 # Analytical geometric amplification factor 
r_vertex = 0.1e-6 # Effective radius of curvature at the vertex (0.1 um = 1e-7 m) 

# Exact calculation of the collapse distance using the Alpert model 
d_collapse_m = (beta - 2) * r_vertex 
d_collapse_mm = d_collapse_m * 1000 # Converted to mm (~16.315 mm) 

# Generate an interelectrode distance vector (in mm) from 0.5 mm to 25 mm 
d_mm = np.linspace(0.5, 25, 1000) 

# ============================================================================= 
# CURRENT REGIONS MODELING (FOWLER-NORDHEIM & ARC) 
# ============================================================================= 
current = np.zeros_like(d_mm) 

for i, d in enumerate(d_mm): 
    if d < d_collapse_mm: 
        # Region 3: Collapse by Metallic Vapor Arc (Dead short circuit) 
        current[i] = 10 # Visual saturation value in the graph (10 mA) 
    else: 
        # Region 2: Field Emission (Simplified Fowler-Nordheim Law) 
        E0 = V_electrode / (d / 1000) # V/m 
        E_local = beta * E0 # Amplified local field at the vertex 
 
        # Typical constants for Tungsten/Molybdenum 
        A = 1.54e-6 
        B = 6.83e9 
        phi = 4.5 
 
        if E_local > 0: 
            J = (A * (E_local**2) / phi) * np.exp(-(B * (phi**1.5)) / E_local) 
            current[i] = J * 1e-18 + 1e-12 
        else: 
            current[i] = 1e-12 

# ============================================================================= 
# PLOT CONSTRUCTION (PHENOMENA MAPPING) 
# ============================================================================= 
plt.rcParams['savefig.dpi'] = 300
plt.figure(figsize=(12, 7.5), dpi=100) 

# Draw the main current curve 
plt.plot(d_mm, current, color='#1f77b4', linewidth=2.5, label='Theoretical Interelectrode Current') 

# Dashed vertical line 
plt.axvline(x=d_collapse_mm, color='#d62728', linestyle='--', linewidth=2, 
            label=f'Anodic-Thermal Breakdown ($d_{{collapse}} \\approx {d_collapse_mm:.3f}$ mm)') 

# Region shading 
plt.axvspan(d_collapse_mm + 5, 25, color='#e2ecc8', alpha=0.4, label='Region 1: Insulating Dielectric Vacuum') 
plt.axvspan(d_collapse_mm, d_collapse_mm + 5, color='#cee5f2', alpha=0.4, label='Region 2: Field Emission') 
plt.axvspan(d_collapse_mm, d_collapse_mm + 1.5, color='#fde2e4', alpha=0.6, 
            label='Critical Zone: Vacuum Birefringence (QED Effects)') 
plt.axvspan(0.5, d_collapse_mm, color='#fbc4b6', alpha=0.4, label='Region 3: Metal Vapor Arc') 

# Axis configuration and font size adjustments (Increased to 14) 
plt.yscale('log') 
plt.xlim(0.5, 25) 
plt.ylim(1e-13, 50) 

# Font size 14 for scale numbers (Ticks) 
plt.xticks(fontsize=14) 
plt.yticks(fontsize=14) 

# Technical labels and professional titles 
plt.title('Mapping of Electrodynamic Phenomena in High Vacuum\n(David Morin, Harvard University, 2002 Anode vs. Rogowski Cathode @ 50 kV)', 
          fontsize=13, fontweight='bold', pad=15) 
plt.xlabel('Interelectrode Distance ($d$) [mm]', fontsize=14) 
plt.ylabel('Estimated Electric Current ($I$) [A]', fontsize=14) 

# Text annotations with adjusted positions (Lower Y values) 
plt.text(20, 1e-10, 'Classical Insulation\n$I \\approx 0$', color='#4b5320', 
         fontsize=14, ha='center', weight='bold') 
plt.text(d_collapse_mm + 3, 1e-7, 'Quantum Tunneling\nEffect', color='#0b3c5d', 
         fontsize=14, ha='center', weight='bold') 
plt.text(d_collapse_mm + 0.3, 1e-4, 'Vacuum\nPolarization\n(QED)', 
         color='#6f1d1b', fontsize=14, ha='left', weight='bold') 

# Intact position matching the layout specification 
plt.text(d_collapse_mm + 11, 0.3, 'Tungsten /\nMolybdenum \nArc', 
         color='#780000', fontsize=14, ha='center', weight='bold') 

# Grid and legend aesthetics 
plt.grid(True, which="both", ls=":", alpha=0.6) 
plt.legend(loc='lower left', framealpha=0.95, fontsize=14) 
plt.tight_layout() 

# Display the graphical window 
plt.show() 
