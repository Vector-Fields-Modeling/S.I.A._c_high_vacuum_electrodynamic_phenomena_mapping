# High-Vacuum Electrodynamic Phenomena Mapping

This component provides the theoretical parametrization and mathematical modeling of electrical current behavior across varying interelectrode distances under high vacuum conditions ($\(50 \text{ kV}\)$ applied potential). It maps the transition thresholds between standard vacuum insulation, quantum effects, and full dielectric collapse.

## 📊 Visual Output

The script simulates a unified electrodynamic continuum, rendering a comprehensive logarithmic multi-region plot:
* **Current Characteristic Curve:** Tracks the estimated interelectrode current $\(I\)$ in Amperes across a continuous sweep of distances $\(d\)$ from $\(0.5 \text{ mm}\) to \(25 \text{ mm}\)$.
* **Phenomenological Regions:** Categorizes vacuum behavior into four distinct shaded zones based on physical scaling limits:
  * **Region 1 (Insulating Dielectric Vacuum):** Classical electrostatic isolation regime where current approaches zero.
  * **Region 2 (Field Emission):** Quantum tunneling effect governed by field-induced barrier reduction.
  * **Critical Zone (Vacuum Birefringence / QED Effects):** High localized field intensity thresholds near the anode interface.
  * **Region 3 (Metal Vapor Arc):** Post-breakdown regime simulating a full short-circuit saturation state once the critical anodic-thermal breakdown gap $\(d_{\text{collapse}} \approx 16.315 \text{ mm}\)$ is crossed.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Evaluates field emission currents via a simplified Fowler-Nordheim framework leveraging local geometric field amplification factors $\(\beta = 16,317\)$ and models sudden thermal arc transitions using an analytical Alpert collapse routine.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Processes numerical continuous solvers to instantly render automated shaded span annotations and technical vector tags onto a standalone graphic window.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```
2. Run the computational script:
   ```bash
   python high_vacuum_electrodynamic_phenomena_mapping.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
