from io import BytesIO
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from matplotlib.patches import Circle
from physics import (
    generate_event,
    DETECTOR_RADII
)
from reconstruction import analyse_event
def fig_to_bytes(fig):
    buffer = BytesIO()
    fig.savefig(
        buffer,
        format="png",
        dpi=300,
        bbox_inches="tight"
    )
    buffer.seek(0)
    return buffer.getvalue()
st.set_page_config(
    page_title="Particle Physics Event Display",
    page_icon="⚛️",
    layout="wide"
)
st.title(
    "High-Energy Particle Collision and Detection System"
)
st.markdown(
    """
    Computational modelling of particle trajectories,
    magnetic-field interactions, detector measurements
    and track reconstruction.
    """
)
st.sidebar.header("Event Configuration")
particle_count = st.sidebar.slider(
    "Particle multiplicity",
    4,
    40,
    15
)
magnetic_field = st.sidebar.slider(
    "Magnetic field strength (T)",
    0.5,
    5.0,
    3.8,
    0.1
)
resolution = st.sidebar.select_slider(
    "Detector spatial resolution (mm)",
    options=[0.05, 0.10, 0.15, 0.20, 0.30, 0.50],
    value=0.15
)
seed = st.sidebar.number_input(
    "Random seed",
    min_value=0,
    max_value=100000,
    value=42
)
if st.sidebar.button(
    "Generate Collision Event",
    type="primary"
):
    st.session_state["event"] = generate_event(
        particle_count,
        magnetic_field,
        seed,
        resolution / 1000
    )
    st.session_state["magnetic_field"] = magnetic_field
if "event" not in st.session_state:
    st.info(
        "Configure the event parameters and generate "
        "a collision event to begin."
    )
    st.stop()
event = st.session_state["event"]
magnetic_field = st.session_state["magnetic_field"]
charged = [
    p for p in event if p["charge"] != 0
]
neutral = [
    p for p in event if p["charge"] == 0
]
total_hits = sum(
    len(p["hits"]) for p in event
)
st.divider()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Generated Particles", len(event))
c2.metric("Charged Particles", len(charged))
c3.metric("Neutral Particles", len(neutral))
c4.metric("Detector Measurements", total_hits)
st.divider()
st.subheader("Detector Event Display")
tab2d, tab3d = st.tabs([
    "2D Transverse View",
    "3D Detector View"
])
with tab2d:
    fig, ax = plt.subplots(figsize=(9, 9))
    for index, radius in enumerate(DETECTOR_RADII):
        ax.add_patch(
            Circle(
                (0, 0),
                radius,
                fill=False,
                linestyle="--",
                linewidth=1,
                edgecolor="gray"
            )
        )
        ax.text(
            radius,
            0,
            f"L{index + 1}",
            fontsize=8
        )
    for particle in event:
        trajectory = particle["trajectory"]
        color = (
            "red" if particle["charge"] > 0
            else "blue" if particle["charge"] < 0
            else "green"
        )
        ax.plot(
            trajectory[:, 0],
            trajectory[:, 1],
            color=color,
            linewidth=1.1,
            alpha=0.75
        )
        hits = particle["hits"]
        if hits:
            ax.scatter(
                [h["x"] for h in hits],
                [h["y"] for h in hits],
                color=color,
                s=20,
                edgecolors="black",
                linewidths=0.3
            )
    ax.scatter(
        0,
        0,
        marker="*",
        color="black",
        s=120,
        label="Collision vertex"
    )
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.set_title("Transverse Detector Cross-Section")
    ax.set_aspect("equal")
    ax.grid(alpha=0.2)
    ax.legend()
    st.pyplot(
        fig,
        use_container_width=True
    )
    st.download_button(
        "Download 2D Event Display",
        data=fig_to_bytes(fig),
        file_name="event_display_2d.png",
        mime="image/png"
    )
    plt.close(fig)
with tab3d:
    fig3d = go.Figure()
    theta = np.linspace(0, 2 * np.pi, 40)
    z_values = np.linspace(-1.5, 1.5, 20)
    theta_grid, z_grid = np.meshgrid(
        theta,
        z_values
    )
    for radius in DETECTOR_RADII:
        x_surface = radius * np.cos(theta_grid)
        y_surface = radius * np.sin(theta_grid)
        fig3d.add_trace(
            go.Surface(
                x=x_surface,
                y=y_surface,
                z=z_grid,
                opacity=0.09,
                showscale=False,
                colorscale="Blues",
                hoverinfo="skip"
            )
        )
    for particle in event:
        trajectory = particle["trajectory"]
        color = (
            "red" if particle["charge"] > 0
            else "blue" if particle["charge"] < 0
            else "green"
        )
        fig3d.add_trace(
            go.Scatter3d(
                x=trajectory[:, 0],
                y=trajectory[:, 1],
                z=trajectory[:, 2],
                mode="lines",
                line=dict(
                    color=color,
                    width=4
                ),
                name=f"Particle {particle['particle_id']}"
            )
        )
        hits = particle["hits"]
        if hits:
            fig3d.add_trace(
                go.Scatter3d(
                    x=[h["x"] for h in hits],
                    y=[h["y"] for h in hits],
                    z=[h["z"] for h in hits],
                    mode="markers",
                    marker=dict(
                        color=color,
                        size=3
                    ),
                    showlegend=False
                )
            )
    fig3d.add_trace(
        go.Scatter3d(
            x=[0],
            y=[0],
            z=[0],
            mode="markers",
            marker=dict(
                color="black",
                size=6,
                symbol="diamond"
            ),
            name="Collision vertex"
        )
    )
    fig3d.update_layout(
        title="Three-Dimensional Detector Event Display",
        scene=dict(
            xaxis_title="x (m)",
            yaxis_title="y (m)",
            zaxis_title="z (m)",
            aspectmode="data"
        ),
        height=750
    )
    st.plotly_chart(
        fig3d,
        use_container_width=True
    )
    st.download_button(
        "Download Interactive 3D Event Display",
        data=fig3d.to_html(full_html=True),
        file_name="event_display_3d.html",
        mime="text/html"
    )
st.divider()
st.subheader("Particle Track Reconstruction")
records = analyse_event(
    event,
    magnetic_field
)
df = pd.DataFrame(records)
if df.empty:
    st.warning(
        "No charged-particle tracks could be reconstructed."
    )
else:
    successful = len(df)
    efficiency = (
        successful / len(charged)
    ) * 100 if charged else 0
    mean_error = df[
        "Relative pT Error (%)"
    ].mean()
    charge_accuracy = (
        df["True Charge"]
        == df["Reconstructed Charge"]
    ).mean() * 100
    a, b, c = st.columns(3)
    a.metric(
        "Track Reconstruction Efficiency",
        f"{efficiency:.1f}%"
    )
    b.metric(
        "Mean Momentum Error",
        f"{mean_error:.3f}%"
    )
    c.metric(
        "Charge Identification Accuracy",
        f"{charge_accuracy:.1f}%"
    )
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )
    st.subheader("Momentum Reconstruction Accuracy")
    fig_error, ax_error = plt.subplots(figsize=(9, 4))
    ax_error.hist(
        df["Relative pT Error (%)"],
        bins=15,
        edgecolor="black"
    )
    ax_error.set_xlabel("Relative momentum error (%)")
    ax_error.set_ylabel("Number of particles")
    ax_error.grid(alpha=0.2)
    st.pyplot(
        fig_error,
        use_container_width=True
    )
    plt.close(fig_error)
    st.subheader("Generated versus Reconstructed Momentum")
    fig_comparison, ax_comparison = plt.subplots(
        figsize=(7, 6)
    )
    ax_comparison.scatter(
        df["True pT (GeV/c)"],
        df["Reconstructed pT (GeV/c)"]
    )
    minimum = min(
        df["True pT (GeV/c)"].min(),
        df["Reconstructed pT (GeV/c)"].min()
    )
    maximum = max(
        df["True pT (GeV/c)"].max(),
        df["Reconstructed pT (GeV/c)"].max()
    )
    ax_comparison.plot(
        [minimum, maximum],
        [minimum, maximum],
        linestyle="--",
        color="red"
    )
    ax_comparison.set_xlabel("True pT (GeV/c)")
    ax_comparison.set_ylabel("Reconstructed pT (GeV/c)")
    ax_comparison.grid(alpha=0.2)
    st.pyplot(
        fig_comparison,
        use_container_width=True
    )
    plt.close(fig_comparison)
    st.download_button(
        "Download Reconstruction Data",
        data=df.to_csv(index=False),
        file_name="particle_reconstruction.csv",
        mime="text/csv"
    )
st.divider()
st.caption(
    "Durodola Daniel | Computational Physics and Scientific Computing"
)
st.caption(
    "This application implements a simplified detector-level "
    "model using synthetic particle events and idealized "
    "magnetic-field propagation."
)
