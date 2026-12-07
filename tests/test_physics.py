import numpy as np

from physics import (
    particle_position,
    generate_event
)

from reconstruction import (
    fit_circle,
    reconstruct_particle
)


def test_particle_starts_at_origin():

    position = particle_position(
        0,
        2,
        1,
        0.5,
        0.2,
        3.8
    )

    assert np.allclose(position, [0, 0, 0])


def test_neutral_particle_moves_straight():

    position = particle_position(
        1,
        2,
        0,
        0,
        0,
        3.8
    )

    assert np.allclose(position, [1, 0, 0])


def test_particle_trajectory_is_finite():

    trajectory = particle_position(
        np.linspace(0, 1, 100),
        2,
        1,
        0.5,
        0.2,
        3.8
    )

    assert np.all(np.isfinite(trajectory))


def test_circle_reconstruction():

    theta = np.linspace(0, 2 * np.pi, 50)

    x = 3 + 2 * np.cos(theta)
    y = -1 + 2 * np.sin(theta)

    result = fit_circle(x, y)

    assert result is not None

    cx, cy, radius = result

    assert np.isclose(cx, 3, atol=1e-5)
    assert np.isclose(cy, -1, atol=1e-5)
    assert np.isclose(radius, 2, atol=1e-5)


def test_event_reproducibility():

    first = generate_event(10, 3.8, seed=42)
    second = generate_event(10, 3.8, seed=42)

    for a, b in zip(first, second):

        assert a["pt"] == b["pt"]
        assert a["charge"] == b["charge"]

        assert np.allclose(
            a["trajectory"],
            b["trajectory"]
        )


def test_momentum_reconstruction():

    event = generate_event(
        30,
        3.8,
        seed=42,
        resolution=0
    )

    errors = []

    for particle in event:

        if particle["charge"] == 0:
            continue

        result = reconstruct_particle(
            particle["hits"],
            3.8
        )

        if result is None:
            continue

        errors.append(
            abs(
                result["pt_reconstructed"]
                - particle["pt"]
            ) / particle["pt"]
        )

    assert len(errors) > 0

    assert np.median(errors) < 1e-4
