# PyPI Package Stats launch film

## Concept

1. PyPI Package Stats ingests PyPI download events, models them locally in DuckDB with dbt, and serves an interactive Evidence dashboard.
2. The dashboard tracks 1,086,749 ingestr downloads across 136 countries in the local snapshot.
3. The visual hook is the contrast between a stream of event rows and the large, resolved download count.
4. Recreate the Evidence Overview with its DateRange, three KPI cards, and daily trend. Use real query results from the read-only DuckDB snapshot.
5. Twenty-one seconds gives the filter interaction and final frame room to settle.
6. Polished tone with the look of a technical field report. Direct copy, quick entrances, and long holds.
7. A clean music bed with a filter click and two restrained reveal accents.
8. I built PyPI Package Stats to turn BigQuery’s public PyPI logs into a dashboard for ingestr, with DuckDB and dbt doing the work locally.
9. Filter ingestr events in BigQuery → model them in local DuckDB → select a month in Evidence and see the trend and range KPIs update.

## Format and look

Landscape, 1920 × 1080, 21 seconds. Evidence blue #2563eb and dark base #09090b anchor the film. The dashboard keeps its white base #ffffff and chart blue #236aa4. Use Segoe UI for headlines and Consolas for source details. Event rows in the introduction are illustrative.

## Storyboard

| Time | Picture | Motion and sound |
|---|---|---|
| 0–3.7 | “What does a million downloads look like?” beside a stream of ingestr event fields. | Rows enter in sequence under the music. Wipe to the pipeline. |
| 3.7–8.74 | “From raw events to a local star schema.” BigQuery, DuckDB + dbt, and Evidence appear in order. | A blue signal moves across the steps. Soft impact on the first step. |
| 8.74–17.47 | Evidence Overview. Select September 2026. Downloads in range change to 31,037 and the daily average becomes 1,035. All-time downloads stay at 1,086,749. | Cursor clicks the date range and the chart redraws. Labels stay settled. Wipe to the final title. |
| 17.47–21 | “PyPI Package Stats” with 1,086,749 downloads and 136 countries. | Title and metrics arrive on a music accent. Hold while music fades. |

## Audio

Use Happy Beats / Business Moves Vol. 12 by Sascha Ende. The bundled cue preset places strong accents at 8.74 and 17.47 seconds. The 4.39, 4.91, and 5.34 beat window can guide signal movement. Keep the filter action readable and put one click on selection. Use a subtle RMS-driven backlight on the pipeline rail.

## Voice-over

1. “What can a million downloads tell you?”
2. “BigQuery supplies the events. DuckDB and dbt model them locally.”
3. “Pick a month in Evidence. The trend and the range totals update together.”
4. “That's PyPI Package Stats.”

Use Kokoro’s af_heart voice. Lower the music under narration and bring it back for the final hold. Accent the pipeline, the opening and selection of the date control, and the title.
