# Verified benchmark report

Source: [GitHub Actions run 49462008368](https://github.com/evonyxpro/gridsense/actions/runs/49462008368), 15 December 2026. Unit tests and HTTP endpoint smoke tests passed.

Both policies: served 152.2535 kWh, unmet 98.8189 kWh, curtailed 69.9579 kWh. Battery state stayed within 0–5 kWh. The reserve policy showed no aggregate advantage; future work should evaluate priority loads and forecast-driven dispatch.

See [methodology](methodology.md) for experimental assumptions and limitations.
