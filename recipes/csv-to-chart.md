# CSV → chart / report numbers

**Intent:** answer a question from tabular data and show it.

**Tools:** `duckdb` → `matplotlib` (or `vega-lite` for web)

1. Query first, chart second:
   `duckdb -c "SELECT month, sum(amount) FROM 'sales.csv' GROUP BY 1 ORDER BY 1"`
2. Check totals against the raw file (`SELECT count(*), sum(amount) ...`)
   before trusting any grouping.
3. Plot from the queried result, labeled axes, units in the title.
4. **Verify:** chart values equal query output; row count in = rows accounted
   for (grouped + explicitly excluded); no silent null-dropping.
