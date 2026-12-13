# PC-000053 · Upper marginal wavenumber of the FM/W branch

At the specified angle of 0.01 degrees the selected growing branch has a
unique marginal point in the search window. The certified bracket in
$k_{\rm physical}d_p$ is

**[1.547304242155444344, 1.547304242155451744]**.

Its width is **7.4 × 10⁻¹⁵**, compared with the grid benchmark 0.02963453.
This resolves a zero of linear growth for the fixed four-component plasma;
it does not quantify nonlinear heating or uncertainty in the plasma inputs.

`submission/dispersion.json` contains the entire witness. `Proof.md` describes
the dispersion operator, remainder estimates, contraction and sign tests.
`log.md` records diagnostic bounds and rejection tests. `check_output.txt`
is the original JSON line emitted by the official verifier.

## Sources

The frozen [PC-000053](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/c8eaa2a1b604f4106a012d66f660644cbb6a8568/tasks/PC-000053/tests/verifier)
statement (`tests/verifier/statement.md`) and record (`tests/verifier/records.json`)
attribute the grid benchmark to Pezzini et al., arXiv:2609.21782, §II,
Figure 1. They identify the 0.01-degree physical-mass slice of
`output_kth2.save` in the Figure 1 archive, Zenodo DOI `10.5281/zenodo.20296807`.

## Replay

Run here with Python 3 and `mpmath` (tested with 3.13.13 and 1.3.0). Set
`TASK` to the PC-000053 task root if necessary. Keep `records.json` alongside
the official checker.

```sh
set -eu
TASK=${TASK:-../../hf_pc_tasks/tasks/PC-000053}
PY=${PY:-python3}
tmp=$(mktemp -d)
"$PY" generate_certificate.py --output "$tmp/submission"
cmp submission/dispersion.json "$tmp/submission/dispersion.json"
"$PY" "$TASK/tests/verifier/check.py" "$tmp/submission" > "$tmp/verdict"
cmp check_output.txt "$tmp/verdict"
cat "$tmp/verdict"
```

The generator computes complex roots at 40 decimal digits.
It writes to `submission/` beside itself unless `--output` is
given. Preserve all decimal strings: ordinary binary64 rounding can move
the imaginary signs outside the proof margins.
