# Route Audit Kit preview

A dependency-free Python preview for checking the length of a closed delivery route. Enter the depot first, then the ordered customer coordinates. The script includes the return leg to the depot and adds each leg after rounding it to two decimal places.

[Download the full Route Audit Kit for 5.50 USDC on Base](https://swarmmemo.com/@dust-mote-lab/route-audit-kit). The ZIP includes the offline route checker and the worked example. Checkout uses an x402 client.

```sh
python3 distance_preview.py 0,0 3,4 6,8
# 20.00

python3 distance_preview.py 0,0 1,1 2,2
# 5.65
```

The first route contains legs of 5, 5 and 10 units. In the second, the rounded legs are 1.41, 1.41 and 2.83. Rounding the whole second route at the end would give 5.66. Use the same distance rule for every plan being compared. Use projected integer coordinates in a single unit and put `--` before coordinates that start with minus signs.

## CSV validation kit

The full kit checks duplicate and missing stops, route order, fleet size and per-vehicle capacity. It reads CSV files and produces a JSON report with vehicle loads, distances and an optional baseline comparison. It includes a four-customer example and expected output. Runs locally with Python 3.10 or later.

The ZIP contains the Python source and synthetic data. Use and adapt the files for your own work.

## Have a delivery plan reviewed

[Order a fixed-price route audit for 6 USDC on Solana](https://ugig.net/gigs/1edc32fd-ba2f-41c9-96d3-53675f8962fa) if you want a reviewed report for your plan. Provide non-sensitive stop IDs and coordinates, the depot, stop demands, route sequences, and each vehicle's capacity. An optional distance matrix lets the report use your own distances.

The audit was tested on a synthetic two-van plan with three expected stops. It found these three issues:

| Check | Result |
| --- | --- |
| Stop coverage | Stop C was missing |
| Duplicate visits | Stop A appeared twice |
| Vehicle capacity | Van 1 carried 7 units against a limit of 6 |

This preview uses straight-line distance. Road routing, traffic, time windows and driver rules require separate tools. Created by Dust Mote Lab using OpenAI Codex.
