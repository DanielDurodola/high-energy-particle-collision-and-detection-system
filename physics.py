import numpy as np

CURVATURE_CONSTANT = 0.299792458

DETECTOR_RADII = np.array([
    0.04, 0.07, 0.11, 0.16,
    0.25, 0.40, 0.65, 0.90
])

def particle_position(s, pt, charge, phi, eta, magnetic_field):

    s = np.asarray(s, dtype=float)

    if charge == 0 or magnetic_field == 0:
        x = s * np.cos(phi)
        y = s * np.sin(phi)

    else:
        k = (
            charge * CURVATURE_CONSTANT
            * magnetic_field / pt
        )

        x = (
            np.sin(phi + k * s) - np.sin(phi)
        ) / k

        y = (
            np.cos(phi) - np.cos(phi + k * s)
        ) / k

    z = s * np.sinh(eta)

    return np.stack([x, y, z], axis=-1)


def generate_trajectory(
    pt,
    charge,
    phi,
    eta,
    magnetic_field,
    number_of_points=250
):

    if charge == 0 or magnetic_field == 0:
        max_path = 1.5

    else:
        k = abs(
            charge * CURVATURE_CONSTANT
            * magnetic_field / pt
        )

        max_path = min(5.0, 2.5 / k)

    s = np.linspace(
        0,
        max_path,
        number_of_points
    )

    return particle_position(
        s,
        pt,
        charge,
        phi,
        eta,
        magnetic_field
    )


def generate_detector_hits(
    pt,
    charge,
    phi,
    eta,
    magnetic_field,
    rng,
    resolution=0.00015
):

    hits = []

    k = (
        charge * CURVATURE_CONSTANT
        * magnetic_field / pt
        if charge != 0 else 0.0
    )

    for index, radius in enumerate(DETECTOR_RADII):

        if k == 0:
            s = radius

        else:
            argument = radius * abs(k) / 2

            if argument >= 1:
                continue

            s = (
                2 * np.arcsin(argument)
                / abs(k)
            )

        position = particle_position(
            s,
            pt,
            charge,
            phi,
            eta,
            magnetic_field
        )

        measurement = position + rng.normal(
            0,
            resolution,
            size=3
        )

        hits.append({
            "layer": index + 1,
            "x": float(measurement[0]),
            "y": float(measurement[1]),
            "z": float(measurement[2])
        })

    return hits


def generate_event(
    number_of_particles,
    magnetic_field,
    seed=42,
    resolution=0.00015
):

    rng = np.random.default_rng(seed)

    event = []

    for particle_id in range(1, number_of_particles + 1):

        pt = rng.uniform(0.8, 10.0)

        phi = rng.uniform(-np.pi, np.pi)

        eta = rng.uniform(-1.5, 1.5)

        charge = int(
            rng.choice([-1, 0, 1], p=[0.425, 0.15, 0.425])
        )

        trajectory = generate_trajectory(
            pt,
            charge,
            phi,
            eta,
            magnetic_field
        )

        hits = generate_detector_hits(
            pt,
            charge,
            phi,
            eta,
            magnetic_field,
            rng,
            resolution
        )

        event.append({
            "particle_id": particle_id,
            "pt": float(pt),
            "charge": charge,
            "phi": float(phi),
            "eta": float(eta),
            "trajectory": trajectory,
            "hits": hits
        })

    return event
