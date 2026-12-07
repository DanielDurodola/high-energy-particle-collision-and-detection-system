import numpy as np

from scipy.optimize import least_squares

CURVATURE_CONSTANT = 0.299792458


def fit_circle(x, y):

    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)

    if len(x) < 3:
        return None

    matrix = np.column_stack([
        x, y, np.ones(len(x))
    ])

    target = -(x**2 + y**2)

    parameters, _, rank, _ = np.linalg.lstsq(
        matrix,
        target,
        rcond=None
    )

    if rank < 3:
        return None

    D, E, F = parameters

    cx = -D / 2
    cy = -E / 2

    radius_squared = cx**2 + cy**2 - F

    if radius_squared <= 0:
        return None

    initial_radius = np.sqrt(radius_squared)

    def residual(parameters):

        center_x, center_y, radius = parameters

        return (
            np.sqrt(
                (x - center_x)**2
                + (y - center_y)**2
            ) - radius
        )

    result = least_squares(
        residual,
        [cx, cy, initial_radius],
        loss="soft_l1",
        f_scale=0.00015,
        max_nfev=500
    )

    center_x, center_y, radius = result.x

    if not result.success:
        return None

    if not np.isfinite(radius) or radius <= 0:
        return None

    return center_x, center_y, radius


def reconstruct_particle(hits, magnetic_field):

    if len(hits) < 3 or magnetic_field == 0:
        return None

    hits = sorted(
        hits,
        key=lambda hit: hit["layer"]
    )

    x = np.array([h["x"] for h in hits])
    y = np.array([h["y"] for h in hits])
    z = np.array([h["z"] for h in hits])

    circle = fit_circle(x, y)

    if circle is None:
        return None

    cx, cy, radius = circle

    angles = np.unwrap(
        np.arctan2(y - cy, x - cx)
    )

    angular_change = angles[-1] - angles[0]

    if abs(angular_change) < 1e-10:
        return None

    orientation = np.sign(angular_change)

    reconstructed_charge = int(
        orientation * np.sign(magnetic_field)
    )

    path_lengths = (
        radius * np.abs(angles - angles[0])
    )

    longitudinal_fit = np.polyfit(
        path_lengths,
        z,
        1
    )

    longitudinal_slope = longitudinal_fit[0]

    reconstructed_eta = np.arcsinh(
        longitudinal_slope
    )

    reconstructed_pt = (
        CURVATURE_CONSTANT
        * abs(magnetic_field)
        * radius
    )

    residuals = (
        np.sqrt((x - cx)**2 + (y - cy)**2)
        - radius
    )

    return {
        "pt_reconstructed": float(reconstructed_pt),
        "charge_reconstructed": reconstructed_charge,
        "eta_reconstructed": float(reconstructed_eta),
        "radius": float(radius),
        "center_x": float(cx),
        "center_y": float(cy),
        "fit_residual": float(
            np.sqrt(np.mean(residuals**2))
        )
    }


def analyse_event(event, magnetic_field):

    records = []

    for particle in event:

        if particle["charge"] == 0:
            continue

        reconstructed = reconstruct_particle(
            particle["hits"],
            magnetic_field
        )

        if reconstructed is None:
            continue

        true_pt = particle["pt"]

        reconstructed_pt = (
            reconstructed["pt_reconstructed"]
        )

        relative_error = (
            abs(reconstructed_pt - true_pt)
            / true_pt
        ) * 100

        records.append({

            "Particle ID": particle["particle_id"],

            "True pT (GeV/c)": true_pt,

            "Reconstructed pT (GeV/c)":
                reconstructed_pt,

            "True Charge": particle["charge"],

            "Reconstructed Charge":
                reconstructed["charge_reconstructed"],

            "True Eta": particle["eta"],

            "Reconstructed Eta":
                reconstructed["eta_reconstructed"],

            "Number of Hits": len(particle["hits"]),

            "Relative pT Error (%)":
                relative_error,

            "Track Fit Residual (m)":
                reconstructed["fit_residual"]

        })

    return records
