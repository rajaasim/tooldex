<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# Data

JSON/YAML, SQL, spreadsheets, tabular and geospatial data.

**Intents:** query CSV/Parquet/JSON with SQL; reshape JSON/YAML in a pipeline; read/write spreadsheets; convert geospatial files

| Tool | In → out | Interface |
|---|---|---|
| DuckDB (`duckdb`) | CSV/Parquet/JSON + SQL → rows, Parquet/CSV out | cli, library |
| GDAL / ogr2ogr (`gdal`) | geo file + options → converted/reprojected geo file | cli, library |
| jq (`jq`) | JSON + filter → JSON/text stdout | cli |
| openpyxl (`openpyxl`) | .xlsx → cell values, .xlsx out | library |
| pandas (`pandas`) | CSV/Excel/JSON → DataFrame, CSV/Excel out | library |
| Polars (`polars`) | CSV/Parquet/DataFrame → DataFrame, Parquet/CSV | library |
| PostgreSQL (`postgres`) | SQL + data → rows, JSON | service, cli, library |
| QGIS (`qgis`) | geo layers → maps, processed layers | desktop-app, cli |
| Redis (`redis`) | commands → values/streams | service, cli, library |
| SQLite (`sqlite`) | .db file + SQL → rows, CSV/JSON/dump | cli, library |
| Valkey (`valkey`) | commands → values/streams | service, cli |
| yq (mikefarah) (`yq`) | YAML/JSON/XML file + expression → YAML/JSON/text | cli |

### DuckDB (`duckdb`)

In-process SQL analytics over CSV/Parquet/JSON; no server.

- **Reach for it when:** query CSV/Parquet/JSON with SQL; convert data formats; local analytics without a DB server
- **Interface:** cli, library
- **In → out:** CSV/Parquet/JSON + SQL → rows, Parquet/CSV out
- **Install:** `curl https://install.duckdb.org | sh (or pip install duckdb)`
- **Usage:** `duckdb -c "SELECT count(*) FROM 'data.csv'"`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Extensions may download on first use.
- **Alternatives:** sqlite, pandas, polars
- **Verify:** row count/total matches raw file before trusting groupings
- **License:** MIT · **Docs:** https://duckdb.org/ · checked 2026-12-16

### GDAL / ogr2ogr (`gdal`)

Geospatial format conversion/reprojection: Shapefile, GeoJSON, GeoPackage, PostGIS.

- **Reach for it when:** convert/reproject vector geo files; inspect raster/vector geo data
- **Interface:** cli, library
- **In → out:** geo file + options → converted/reprojected geo file
- **Install:** `apt install gdal-bin (or brew install gdal)`
- **Usage:** `ogr2ogr -f GPKG output.gpkg input.shp`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Wrong CRS handling fails silently — always state source/target SRS.
- **Alternatives:** qgis
- **Verify:** ogrinfo output layer/feature count and CRS match intent
- **License:** MIT/X11-style · **Docs:** https://gdal.org/programs/ogr2ogr.html · checked 2026-12-16

### jq (`jq`)

JSON filter/reshape/validate in shell pipelines.

- **Reach for it when:** filter/reshape JSON in a pipeline; validate JSON and extract fields
- **Interface:** cli
- **In → out:** JSON + filter → JSON/text stdout
- **Install:** `apt install jq (or brew install jq)`
- **Usage:** `jq -r '.name' data.json`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** yq, duckdb
- **Verify:** jq -e exits non-zero on missing/false result — use it in scripts
- **License:** MIT · **Docs:** https://jqlang.org/ · checked 2026-12-16

### openpyxl (`openpyxl`)

Read/write .xlsx/.xlsm cells, sheets, formatting — no Excel needed.

- **Reach for it when:** read/write Excel files in Python; generate formatted reports
- **Interface:** library
- **In → out:** .xlsx → cell values, .xlsx out
- **Install:** `pip install openpyxl`
- **Usage:** `import openpyxl; wb = openpyxl.load_workbook('file.xlsx')`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
  - Formulas are not evaluated; legacy .xls unsupported.
- **Alternatives:** pandas
- **Verify:** reopen written file and read back key cells
- **License:** MIT · **Docs:** https://openpyxl.readthedocs.io/ · checked 2026-12-16

### pandas (`pandas`)

Python DataFrames: clean/merge/aggregate CSV/Excel/JSON.

- **Reach for it when:** clean/merge tabular data in Python; quick stats over CSV/Excel
- **Interface:** library
- **In → out:** CSV/Excel/JSON → DataFrame, CSV/Excel out
- **Install:** `pip install pandas`
- **Usage:** `import pandas as pd; df = pd.read_csv('data.csv')`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
  - In-memory by default; Excel needs openpyxl.
- **Alternatives:** polars, duckdb
- **Verify:** df.shape and column dtypes; totals vs raw file
- **License:** BSD-3-Clause · **Docs:** https://pandas.pydata.org/ · checked 2026-12-16

### Polars (`polars`)

Fast Rust/Arrow DataFrames, lazy queries, larger-than-pandas workflows.

- **Reach for it when:** fast DataFrame/SQL analytics in Python; lazy/streaming tabular pipelines
- **Interface:** library
- **In → out:** CSV/Parquet/DataFrame → DataFrame, Parquet/CSV
- **Install:** `pip install polars`
- **Usage:** `import polars as pl; df = pl.read_csv('data.csv')`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** pandas, duckdb
- **Verify:** shape/schema; totals vs raw file
- **License:** MIT · **Docs:** https://docs.pola.rs/ · checked 2026-12-16

### PostgreSQL (`postgres`)

Full client-server SQL database; JSONB, full-text, PostGIS, pgvector extensions.

- **Reach for it when:** production relational database; JSON + SQL hybrid queries; vector search with pgvector
- **Interface:** service, cli, library
- **In → out:** SQL + data → rows, JSON
- **Install:** `apt install postgresql (or docker run postgres)`
- **Usage:** `psql -h localhost -U user -d db -c 'SELECT 1'`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
- **Alternatives:** sqlite, duckdb
- **Verify:** pg_isready + a known-row query; backups actually restore
- **License:** PostgreSQL License (MIT-style) · **Docs:** https://www.postgresql.org/ · checked 2026-12-16

### QGIS (`qgis`)

Desktop GIS; processing toolbox also scriptable headlessly (qgis_process).

- **Reach for it when:** map/GIS analysis and cartography; batch geo processing
- **Interface:** desktop-app, cli
- **In → out:** geo layers → maps, processed layers
- **Install:** `apt install qgis`
- **Usage:** `qgis_process run native:buffer --INPUT=in.gpkg --DISTANCE=100 --OUTPUT=out.gpkg`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** gdal
- **Verify:** output layer feature count/geometry spot-check
- **License:** GPL-2.0+ · **Docs:** https://qgis.org/ · checked 2026-12-16

### Redis (`redis`)

In-memory data store: cache, queues, pub/sub, rate limits.

- **Reach for it when:** cache / queue / pub-sub for an app; rate limiting counters
- **Interface:** service, cli, library
- **In → out:** commands → values/streams
- **Install:** `apt install redis-server (or docker run redis)`
- **Usage:** `redis-cli ping`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - License changed in 2024; Valkey is the open fork many distros ship.
- **Alternatives:** valkey, sqlite
- **Verify:** PING/PONG and a set/get round-trip; persistence config checked if data matters
- **License:** RSALv2/SSPL (source-available; Valkey is the BSD fork) · **Docs:** https://redis.io/ · checked 2026-12-16

### SQLite (`sqlite`)

Single-file SQL database; CLI + library in every language. App data, FTS, embedded storage.

- **Reach for it when:** inspect/query a .db file; embedded database for an app; full-text search inside app data (FTS5)
- **Interface:** cli, library
- **In → out:** .db file + SQL → rows, CSV/JSON/dump
- **Install:** `apt install sqlite3`
- **Usage:** `sqlite3 app.db 'SELECT count(*) FROM users;'`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - One writer at a time; fine for embedded, wrong for multi-writer servers.
- **Alternatives:** duckdb, postgres
- **Verify:** PRAGMA integrity_check returns ok; counts match expectations
- **License:** Public domain · **Docs:** https://sqlite.org/cli.html · checked 2026-12-16

### Valkey (`valkey`)

BSD-licensed Redis fork; cache/queues/pub-sub, drop-in compatible.

- **Reach for it when:** Redis-compatible cache/queue, open license
- **Interface:** service, cli
- **In → out:** commands → values/streams
- **Install:** `docker run valkey/valkey`
- **Usage:** `valkey-cli ping`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
- **Alternatives:** redis
- **Verify:** PING/PONG and set/get round-trip
- **License:** BSD-3-Clause · **Docs:** https://valkey.io/ · checked 2026-12-16

### yq (mikefarah) (`yq`)

jq-style query/edit for YAML (also JSON/XML/TOML).

- **Reach for it when:** query/edit YAML config like jq; convert YAML to JSON
- **Interface:** cli
- **In → out:** YAML/JSON/XML file + expression → YAML/JSON/text
- **Install:** `brew install yq (or go install github.com/mikefarah/yq/v4@latest)`
- **Usage:** `yq '.a.b[0].c' file.yaml`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Beware the unrelated Python yq with different syntax.
- **Alternatives:** jq
- **Verify:** query a known key; round-trip edit keeps file valid YAML
- **License:** MIT · **Docs:** https://mikefarah.gitbook.io/yq/ · checked 2026-12-16
