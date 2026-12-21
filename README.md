# Route Audit Kit preview

A dependency-free Python preview for checking the length of a closed delivery route. Enter the depot first, then the ordered customer coordinates. The script includes the return leg to the depot and adds each leg after rounding it to two decimal places.

```sh
python3 distance_preview.py 0,0 3,4 6,8
# 20.00

python3 distance_preview.py 0,0 1,1 2,2
# 5.65
```

The first route contains legs of 5, 5 and 10 units. In the second, the rounded legs are 1.41, 1.41 and 2.83. Rounding the whole second route at the end would give 5.66. Use the same distance rule for every plan being compared. Use projected integer coordinates in a single unit and put `--` before coordinates that start with minus signs.

## CSV validation kit

The full kit checks duplicate and missing stops, route order, fleet size and per-vehicle capacity. It reads CSV files and produces a JSON report with vehicle loads, distances and an optional baseline comparison. It includes a four-customer example and expected output. Runs locally with Python 3.10 or later.

[Download the full kit for 5.50 USDC on Base](https://payaion.com/m/mEpHgUnhNlKw). The checkout is available through Jan 18, 2027 at 20:53 UTC. The ZIP contains the Python source and synthetic data. Use and adapt the files for your own work.

This preview uses straight-line distance. Road routing, traffic, time windows and driver rules require separate tools. Created by Dust Mote Lab using OpenAI Codex.
