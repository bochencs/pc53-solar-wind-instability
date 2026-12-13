"""Continue the near-parallel FM/W root and resolve its growth zero."""

import argparse
import json
from pathlib import Path

from mpmath import mp


if not __debug__:
    raise SystemExit("Run without Python optimization (-O or -OO).")


SPECIES = (
    ("0.0005446", "1", -1, "0.28", "1", "0"),
    ("1", "0.90", 1, "0.32404077", "1.05969", "-0.155"),
    ("1", "0.09", 1, "0.05569226", "0.993344", "1.311"),
    ("1", "0.01", 1, "0.00331034", "4.07306", "2.568"),
)


def plasma(argument):
    return mp.j * mp.sqrt(mp.pi) * mp.exp(-argument**2) * mp.erfc(-mp.j * argument)


def operator(wave):
    parallel = wave * mp.cos(mp.pi / 18000)
    transverse = wave * mp.sin(mp.pi / 18000)
    populations = []
    for row in SPECIES:
        mass, density, charge, beta, anisotropy, drift = map(mp.mpf, row)
        thermal = mp.sqrt(beta / (density * mass))
        strength = density / mass
        coupling = charge * strength / mp.sqrt(anisotropy)
        scale = mass * thermal * mp.sqrt(anisotropy) * transverse
        argument = scale**2 / 2
        weights = [mp.exp(-argument) * mp.besseli(order, argument) for order in range(6)]
        terms = []
        for harmonic in range(-4, 5):
            weight = weights[abs(harmonic)]
            plus = weights[abs(harmonic + 1)]
            minus = weights[abs(harmonic - 1)]
            deriv = (plus + minus) / 2 - weight
            terms.append((
                harmonic * charge / (mass * parallel * thermal),
                strength * (harmonic * (weight - plus) - argument * deriv),
                strength * (-harmonic * (weight - minus) - argument * deriv),
                strength * argument * deriv,
                2 * coupling * harmonic * weight / scale,
                -coupling * scale * deriv,
                2 * strength * weight / anisotropy,
            ))
        populations.append((parallel * thermal, drift / thermal, anisotropy - 1,
                            2 * strength / anisotropy, terms))

    def determinant(frequency):
        light = (frequency / 100)**2
        right = left = light - (wave**2 + parallel**2) / 2
        difference = transverse**2 / 2
        tensor13 = transverse * parallel
        tensor23 = 0
        tensor33 = light - transverse**2
        for speed, drift, anis, factor, terms in populations:
            stream = frequency / speed - drift
            tensor33 += factor * drift * (drift + 2 * stream)
            for shift, cr, cl, cd, c13, c23, c33 in terms:
                resonance = stream - shift
                response = anis + (stream + anis * resonance) * plasma(resonance)
                mixed = stream + (resonance + drift) * response
                axial = stream * resonance + response * (resonance + drift)**2
                right += cr * response
                left += cl * response
                difference += cd * response
                tensor13 += c13 * mixed
                tensor23 += c23 * mixed
                tensor33 += c33 * axial
        plus = tensor13 + tensor23
        minus = tensor13 - tensor23
        coupling = (right * minus**2 + left * plus**2) / 2 - difference * plus * minus
        return right - (difference**2 + coupling / tensor33) / left

    return determinant


def root(wave, guess):
    determinant = operator(wave)
    return mp.findroot(determinant, (guess, guess + mp.mpf("0.00001")), tol=mp.mpf("1e-27"))


def marginal():
    def equations(wave, frequency):
        residual = operator(wave)(frequency)
        return residual.real, residual.imag

    return mp.findroot(equations, (mp.mpf("1.547"), mp.mpf("3.1")), tol=mp.mpf("1e-30"))


def decimal(value):
    scaled = int(mp.nint(value * 10**18))
    whole, frac = divmod(abs(scaled), 10**18)
    return ("-" if scaled < 0 else "") + f"{whole}.{frac:018d}"


def certificate():
    with mp.workdps(40):
        marginal_wave, marginal_frequency = marginal()
        first = mp.mpf("0.8356939559271132")
        split = mp.mpf("1.53")
        waves = [first + (split - first) * index / 170 for index in range(170)]
        waves += [split + mp.mpf(index) / 1000 for index in range(41)]
        half_width = mp.mpf("3.7e-15")
        lower = marginal_wave - half_width
        upper = marginal_wave + half_width
        waves = sorted(waves + [lower, upper])
        threshold = [waves.index(lower), waves.index(upper)]
        guess = mp.mpc("1.20845", "0.03208")
        rows = []
        for wave in waves:
            wave = mp.mpf(decimal(wave))
            guess = root(wave, guess)
            if abs(wave - marginal_wave) < 2 * half_width and abs(guess - marginal_frequency) > mp.mpf("1e-8"):
                raise ArithmeticError("Continuation missed the marginal root")
            rows.append([decimal(wave), decimal(guess.real), decimal(guess.imag)])
        return {"radius": "0.001", "threshold": threshold, "knots": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent / "submission")
    args = parser.parse_args()
    data = certificate()
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "dispersion.json").write_bytes((json.dumps(data, indent=2) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
