# Verification log · PC-000053

2026-12-13 · Python 3.13.13 · mpmath 1.3.0.

The initial trial scale was a width of $2\times10^{-10}$. A real two-variable
solve at 40 decimal digits located the zero for the truncated proposal near
$k=1.54730424215544804352$, $W=3.12651008078901379601$. A half-width of
$10^{-15}$ did not separate the point enclosures from zero. The chosen
$3.7\times10^{-15}$ half-width did; all centers are serialized on a
$10^{-18}$ grid and the common continuation radius is 0.001.

## Interval diagnostics

An additional pass through the public `dispersion` and `point_root` routines
gave the following extrema, rounded outward. Segment numbers are zero-based.

| Test | Bound | Location |
|---|---:|---:|
| Contraction | < 0.036633 | segment 0 |
| Inclusion fraction of radius | < 0.231828 | segment 0 |
| Reference-box contraction | < 0.002725 | knot 0 |
| Growth derivative in the search window | < −0.05868 | segment 170 |
| Growth | > 4.13 × 10⁻¹⁸ | knot 188 |
| Growth | < −4.09 × 10⁻¹⁸ | knot 189 |

The unmodified `tests/verifier/check.py` accepted `submission/` at L3;
`check_output.txt` stores its stdout exactly. Regeneration using `--output`
from a temporary working directory matched all 21830 certificate bytes. The
second official verdict also matched byte for byte. `-O` and `-OO` each
failed before creating an output directory.

## Rejection tests

Each row was applied alone to a fresh temporary copy. Both returned
`valid: false`, L0 and `improves_record: false`.

| Change | Official reason |
|---|---|
| `threshold = [187, 188]` | Right threshold endpoint is not certified damped. |
| `radius = "0.000001"` | Segment 0: The continuation box failed the strict inclusion test. |

## Commands

Run from the package directory. All generated files go to temporary storage.

```sh
set -eu
PY=${PY:-../../.venv/bin/python}
TASK=${TASK:-../../hf_pc_tasks/tasks/PC-000053}
checker="$TASK/tests/verifier/check.py"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
"$PY" -B generate_certificate.py --output "$work/submission"
cmp submission/dispersion.json "$work/submission/dispersion.json"
"$PY" -B "$checker" "$work/submission" > "$work/verdict"
cmp check_output.txt "$work/verdict"
for mode in -O -OO; do
    exit_code=0
    "$PY" -B "$mode" generate_certificate.py --output "$work/$mode" || exit_code=$?
    test "$exit_code" -eq 1
    test ! -e "$work/$mode"
done
"$PY" -B - "$checker" "$work" <<'PY'
import json, subprocess, sys
from pathlib import Path

source = Path("submission/dispersion.json")
changes = [
    (("threshold",), [187, 188]),
    (("radius",), "0.000001"),
]
for index, (path, value) in enumerate(changes):
    data = json.loads(source.read_bytes())
    parent = data
    for key in path[:-1]:
        parent = parent[key]
    parent[path[-1]] = value
    case = Path(sys.argv[2], f"case-{index}")
    case.mkdir()
    (case / source.name).write_text(json.dumps(data))
    result = json.loads(subprocess.check_output([sys.executable, "-B", sys.argv[1], case]))
    print(result["message"])
    assert not result["valid"] and result["milestone"] == "L0" and not result["improves_record"]
PY
```

## SHA-256

```text
e715658b0dbfa7cdf40125e6497b3bfd0b045e9c44855f1a7f8a6d154329a77b  tests/verifier/check.py
dbf5f8b4aa6f951c434c787c9edc77110c8e0b581b96307db23363dce46dd08b  tests/verifier/records.json
3d8e1cb60b597213356be39d32d6a91b803fc44644c76c4a03d505dce3970975  submission/dispersion.json
6e1195e7ae095878fc79d0c13de264c7d0e854a1faf5c9ee03ac41920ea9f75b  check_output.txt
```
