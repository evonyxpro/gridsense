# Research methodology

## Research question
Compare battery dispatch policies under variable solar supply.

## Experimental design
Simulate 336 hourly intervals with seeded solar variability and evening demand. Use a 5 kWh battery, 2 kWh hourly transfer limit and 95% efficiency in each direction. Compare greedy dispatch with a daytime 30% reserve policy using unmet demand and curtailment.

## Reproduction
Run `python experiment.py` and `python -m unittest discover -v`. GitHub Actions stores the generated JSON as a benchmark artifact.

## Limitations
No measured weather, load, battery aging or tariff data. Reserve policy is heuristic, not an optimal controller or forecast.

## Interpretation
Report both baseline and proposed method, including unfavorable outcomes. Do not generalize synthetic results to real-world performance. This is an AI-assisted exploratory prototype, not a peer-reviewed study.
