<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# Diagrams & Charts

Charts, graphs, and diagrams from data or text.

**Intents:** chart data; diagram from text/code; graph layout; map visualization

| Tool | In → out | Interface |
|---|---|---|
| Apache ECharts (`echarts`) | option JSON + data → interactive chart | library, browser |
| D2 (`d2`) | .d2 text → SVG/PNG diagram | cli |
| Graphviz (`graphviz`) | DOT text → SVG/PNG/PDF graph | cli, library |
| Leaflet (`leaflet`) | GeoJSON/markers + tile URL → interactive map | library, browser |
| MapLibre GL (`maplibre`) | style JSON + vector tiles → interactive map | library, browser |
| Matplotlib (`matplotlib`) | data arrays → PNG/SVG/PDF figure | library |
| Mermaid (`mermaid`) | diagram text → SVG/PNG diagram | cli, library, browser |
| PlantUML (`plantuml`) | diagram text → SVG/PNG diagram | cli |
| Plotly (`plotly`) | data → interactive HTML chart, static PNG | library, browser |
| Vega-Lite (`vega-lite`) | JSON spec + data → chart (SVG/PNG/HTML) | library, browser, cli |

### Apache ECharts (`echarts`)

Rich interactive web charts; dashboards, maps, large data.

- **Reach for it when:** dashboard charts in a web app
- **Interface:** library, browser
- **In → out:** option JSON + data → interactive chart
- **Install:** `npm i echarts`
- **Usage:** `import * as echarts from 'echarts'; echarts.init(el).setOption(option)`
- **Constraints:** headless yes · GPU none · network none · browser
- **Alternatives:** plotly, vega-lite
- **Verify:** screenshot of chart with expected series/legend
- **License:** Apache-2.0 · **Docs:** https://echarts.apache.org/ · checked 2026-12-16

### D2 (`d2`)

Modern diagram language with good defaults; text to SVG/PNG.

- **Reach for it when:** clean architecture diagrams from text
- **Interface:** cli
- **In → out:** .d2 text → SVG/PNG diagram
- **Install:** `curl -fsSL https://d2lang.com/install.sh | sh`
- **Usage:** `d2 diagram.d2 diagram.svg`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** mermaid, graphviz, plantuml
- **Verify:** rendered diagram viewed for overlaps/missing links
- **License:** MPL-2.0 · **Docs:** https://d2lang.com/ · checked 2026-12-16

### Graphviz (`graphviz`)

Graph layout engine (dot): dependency/call/state graphs from DOT text.

- **Reach for it when:** layout a graph automatically; dependency/state diagrams
- **Interface:** cli, library
- **In → out:** DOT text → SVG/PNG/PDF graph
- **Install:** `apt install graphviz`
- **Usage:** `dot -Tsvg graph.dot -o graph.svg`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** mermaid, d2
- **Verify:** node/edge count in output matches input
- **License:** EPL-1.0 · **Docs:** https://graphviz.org/ · checked 2026-12-16

### Leaflet (`leaflet`)

Interactive web maps: tiles, markers, GeoJSON layers.

- **Reach for it when:** interactive map in a web page; plot GeoJSON/markers
- **Interface:** library, browser
- **In → out:** GeoJSON/markers + tile URL → interactive map
- **Install:** `npm i leaflet`
- **Usage:** `import L from 'leaflet'; L.map('map').setView([0,0], 2)`
- **Constraints:** headless yes · GPU none · network required · browser
  - Tile usage policies apply (OSM tiles are not a free CDN for heavy apps).
- **Alternatives:** maplibre
- **Verify:** screenshot: tiles load, markers at right coordinates
- **License:** BSD-2-Clause · **Docs:** https://leafletjs.com/ · checked 2026-12-16

### MapLibre GL (`maplibre`)

Vector-tile web maps (open Mapbox GL fork); custom styles, 3D-ish pitch.

- **Reach for it when:** vector-tile interactive map; custom-styled map
- **Interface:** library, browser
- **In → out:** style JSON + vector tiles → interactive map
- **Install:** `npm i maplibre-gl`
- **Usage:** `import maplibregl from 'maplibre-gl'; new maplibregl.Map({ container: 'map', style })`
- **Constraints:** headless yes · GPU none · network required · browser
- **Alternatives:** leaflet
- **Verify:** screenshot: style/tiles render, markers placed
- **License:** BSD-3-Clause · **Docs:** https://maplibre.org/ · checked 2026-12-16

### Matplotlib (`matplotlib`)

Python plotting: line/bar/scatter/heatmap, publication figures.

- **Reach for it when:** chart data in Python; report/publication figures
- **Interface:** library
- **In → out:** data arrays → PNG/SVG/PDF figure
- **Install:** `pip install matplotlib`
- **Usage:** `import matplotlib.pyplot as plt; plt.plot([1,2],[3,4]); plt.savefig('fig.png')`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
  - Use Agg backend headlessly (default in scripts without display).
- **Alternatives:** plotly, vega-lite
- **Verify:** saved figure viewed; axis labels/units present; values match data
- **License:** Matplotlib License (PSF-style) · **Docs:** https://matplotlib.org/ · checked 2026-12-16

### Mermaid (`mermaid`)

Diagrams from text: flowcharts, sequence, ER, Gantt in Markdown.

- **Reach for it when:** diagram from text in docs; flowchart/sequence diagram quickly
- **Interface:** cli, library, browser
- **In → out:** diagram text → SVG/PNG diagram
- **Install:** `npm i -g @mermaid-js/mermaid-cli`
- **Usage:** `mmdc -i diagram.mmd -o diagram.svg`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - CLI uses headless Chrome (puppeteer) under the hood.
- **Alternatives:** graphviz, plantuml, d2
- **Verify:** rendered diagram viewed; all nodes/edges present
- **License:** MIT · **Docs:** https://mermaid.js.org/ · checked 2026-12-16

### PlantUML (`plantuml`)

UML and many diagram types from text; needs Java (Graphviz for some).

- **Reach for it when:** UML sequence/class diagrams from text
- **Interface:** cli
- **In → out:** diagram text → SVG/PNG diagram
- **Install:** `apt install plantuml`
- **Usage:** `plantuml diagram.puml`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** mermaid, d2
- **Verify:** output image exists and participants/messages complete
- **License:** GPL-3.0 · **Docs:** https://plantuml.com/ · checked 2026-12-16

### Plotly (`plotly`)

Interactive charts for web/notebooks; static export via kaleido.

- **Reach for it when:** interactive chart in a web page/notebook
- **Interface:** library, browser
- **In → out:** data → interactive HTML chart, static PNG
- **Install:** `npm i plotly.js-dist (or pip install plotly)`
- **Usage:** `import plotly.express as px; px.line(x=[1,2], y=[3,4]).write_html('fig.html')`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** matplotlib, echarts, vega-lite
- **Verify:** chart renders in browser; hover values match data
- **License:** MIT · **Docs:** https://plotly.com/ · checked 2026-12-16

### Vega-Lite (`vega-lite`)

Declarative chart grammar: JSON spec to chart; great for agents generating specs.

- **Reach for it when:** chart from a JSON spec; agent-generated chart specs
- **Interface:** library, browser, cli
- **In → out:** JSON spec + data → chart (SVG/PNG/HTML)
- **Install:** `npm i vega-lite vega (CLI: npm i -g vega-cli)`
- **Usage:** `vl2svg spec.vl.json chart.svg`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** matplotlib, echarts
- **Verify:** rendered SVG viewed; encodings match fields
- **License:** BSD-3-Clause · **Docs:** https://vega.github.io/vega-lite/ · checked 2026-12-16
