## High-Energy Particle Collision and Detection System

An interactive computational physics application for modelling high-energy particle events, charged-particle trajectories, detector measurements and track reconstruction.

Overview

This project explores fundamental concepts in experimental particle physics through a simplified computational model of a cylindrical particle detector.

It generates synthetic particle events, propagates charged particles through a uniform magnetic field, simulates detector measurements and reconstructs particle trajectories to estimate their transverse momenta.

The application provides an interactive environment for exploring the relationship between particle properties, magnetic fields and detector responses.

Key Features

* Synthetic particle collision event generation.
* Charged-particle propagation in uniform magnetic fields.
* Cylindrical detector geometry and simulated detector hits.
* Circular trajectory fitting using least-squares methods.
* Transverse momentum estimation from track curvature.
* Particle charge identification.
* Interactive 2D event visualization.
* Reconstruction accuracy analysis.
* CSV export of particle reconstruction results.

Physics and Numerical Methods

The implementation incorporates several fundamental relationships from experimental particle physics.

1. Charged-particle motion

Charged particles moving perpendicular to a uniform magnetic field undergo circular motion in the transverse plane.

The transverse radius of curvature is related to momentum by:

[
R = \frac{p_T}{0.299792458|q|B}
]

where:

* (R) is the radius of curvature in metres.
* (p_T) is transverse momentum in GeV/c.
* (q) is charge in units of elementary charge.
* (B) is magnetic field strength in Tesla.

2. Particle trajectory reconstruction

Detector measurements are fitted to a circular trajectory using algebraic least squares.

3. Momentum estimation

The reconstructed curvature is used to estimate transverse momentum.

4. Reconstruction accuracy

Reconstructed values are compared against generated particle properties using relative error measurements.

Technology Stack

* Python
* NumPy
* Pandas
* Matplotlib
* Streamlit
* SciPy
* Pytest

Installation

Clone the repository:

git clone https://github.com/YOUR-USERNAME/particle-physics-event-display.git

Navigate into the project directory:

cd particle-physics-event-display

Create a virtual environment:

python -m venv venv

Activate it:

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Running the Application

Launch the interactive application:

streamlit run app.py

Open the local address displayed in your terminal.

Configure the particle multiplicity, magnetic field strength and random seed to generate collision events and explore detector responses.

Testing

Run the automated test suite:

pytest -v

Scientific Scope and Limitations

This project implements a simplified detector-level model intended for computational physics exploration.

The particle events are generated using illustrative random distributions rather than a complete physical collision generator.

The detector geometry is simplified, and particle propagation assumes a uniform magnetic field with negligible material interactions and energy loss.

The reconstruction procedure uses circular least-squares fitting in the transverse plane.

The model does not implement realistic detector digitization, calorimeter shower development, particle decay chains, or the full complexity of experimental particle identification.

These limitations are important when interpreting the simulated results.

Future Development

Potential extensions include:

* Three-dimensional detector event displays.
* Helical track reconstruction.
* Detector measurement uncertainty studies.
* More advanced track-fitting algorithms.
* Particle identification using simulated detector responses.
* Energy deposition modelling.
* Event data import and analysis.
* Comparisons with established particle physics simulation frameworks.

Author

Durodola Daniel

Physics Undergraduate | Computational Physics | Scientific Computing

License

This project is distributed under the MIT License.