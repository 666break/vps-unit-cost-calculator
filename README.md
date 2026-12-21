# VPS unit cost calculator

A small, dependency-free tool that divides a published VPS monthly price by its published vCPU, RAM and storage specs to show price per GB of RAM, per vCPU and per GB of storage. Open `index.html` in a browser — no build step, no network calls, no third-party scripts.

The comparison data and the method come from [ServerBudget](https://serverbudget.com), which publishes VPS and hosting prices read from official provider pages on a stated date.

## Files

- `index.html` — the calculator. Enter your own plan or read the worked examples in the table.
- `data/vps-plans.csv` — published plans with vCPU, RAM, storage, monthly price, the official source URL and the date the page was read.
- `check.py` — verifies the worked figures against the CSV by recomputing price / spec.

## Method

Each unit figure is `monthly price / published spec`, rounded for display. A spec that is zero or not published produces no figure (`—`) rather than an estimate. The price is what the provider charges, the spec is what the provider states; neither is inferred from the other.

## Limitations

- This is a snapshot, not a live feed. Prices and specs change; verify against the linked official page before deciding.
- Per-unit cost is arithmetic, not a performance benchmark. A cheaper per-GB rate does not imply equal speed, network or support.
- Plans are included only where the provider publishes all three specs. Where a provider publishes a price but no spec, it is left out rather than guessed.

## License

MIT. See `LICENSE`.
