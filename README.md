## High-Energy Particle Collision and Detection System

A computational framework for particle tracking, detector response and collision event reconstruction.

# Overview

This project implements a simplified computational model of high-energy particle detection, exploring the propagation of charged particles through magnetic fields, detector measurements and numerical track reconstruction.

Synthetic particle events are generated and propagated through a simplified cylindrical detector geometry. Simulated detector measurements are subsequently used to reconstruct particle trajectories and estimate transverse momentum and pseudorapidity.

The application combines fundamental particle physics with numerical computation, scientific visualization and interactive data analysis.

# Features

* Synthetic particle collision event generation.
* Charged-particle propagation in uniform magnetic fields.
* Three-dimensional helical particle trajectories.
* Cylindrical detector geometry.
* Simulated detector measurements with configurable spatial resolution.
* Numerical circular track reconstruction.
* Transverse momentum estimation.
* Pseudorapidity reconstruction.
* Particle charge identification.
* Interactive 2D and 3D detector event displays.
* Reconstruction efficiency and accuracy analysis.
* Momentum comparison and error distributions.
* CSV export of reconstruction results.

# Event Visualization

Two-Dimensional Detector Event Display

Three-Dimensional Detector Event Display

Momentum Reconstruction

# Physical Framework

# Charged-Particle Motion

In a uniform magnetic field, a charged particle undergoes circular motion in the transverse plane.

The transverse radius of curvature is related to momentum by:

[
R = \frac{p_T}{0.299792458|q|B}
]

where:

* (R) represents the radius of curvature in metres.
* (p_T) represents transverse momentum in GeV/c.
* (q) represents electric charge in elementary charge units.
* (B) represents magnetic field strength in Tesla.

The longitudinal component of the trajectory is determined by the particle pseudorapidity.

# Track Reconstruction

Detector measurements are fitted to circular trajectories using nonlinear least-squares optimization.

The reconstructed curvature provides an estimate of transverse momentum.

The longitudinal displacement of detector measurements is used to estimate pseudorapidity.

# Performance Evaluation

Reconstructed particle properties are compared against their generated values.

Evaluation metrics include:

* Track reconstruction efficiency.
* Relative transverse momentum error.
* Charge identification accuracy.
* Track fitting residuals.

# Technology Stack

Technology	Application
Python	Core implementation
NumPy	Numerical computation
SciPy	Nonlinear optimization
Pandas	Data analysis
Matplotlib	Scientific plotting
Plotly	Interactive 3D visualization
Streamlit	Interactive application
Pytest	Automated testing

# Installation

Clone the repository:

git clone https://github.com/DurodolaDaniel/particle-physics-event-display.git

Enter the project directory:

cd particle-physics-event-display

Create a virtual environment:

python -m venv venv

Activate the environment.

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

# Running the Application

Launch the application:

streamlit run app.py

The application will display a local address in your terminal.

Open that address in your browser.

Configure the magnetic field, particle multiplicity and detector resolution to generate and investigate particle events.

# Testing

Execute the automated test suite:

pytest -v

# Scientific Assumptions and Limitations

This implementation is a simplified detector-level computational model.

Particle events are generated from illustrative random distributions rather than a complete physical collision generator.

Particle propagation assumes a uniform magnetic field, negligible material interactions and no energy loss.

The detector geometry is idealized, and detector measurements are represented by Gaussian spatial uncertainties.

Charged-particle trajectories are reconstructed using circular fitting in the transverse plane, with longitudinal measurements used to estimate pseudorapidity.

The implementation does not reproduce the complete physics of an experimental detector, including realistic particle decays, electromagnetic showers, hadronic interactions, detector digitization or full detector reconstruction algorithms.

# Future Development

Potential extensions include:

* Advanced helical track reconstruction.
* Improved treatment of measurement uncertainties.
* Kalman filtering for particle tracking.
* Detector material interactions and energy loss.
* Particle decay and secondary vertex reconstruction.
* Calorimeter response modelling.
* Particle identification algorithms.
* Integration with established particle physics simulation frameworks.

# Author

Durodola Daniel

Physics Undergraduate | Computational Physics | Scientific Computing

# License

Distributed under the MIT License.
