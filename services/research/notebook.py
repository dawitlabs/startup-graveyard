import marimo
app=marimo.App()
@app.cell
def _():
    import marimo as mo
    import json
    from pathlib import Path
    path=mo.ui.text(label="Local approved dataset path")
    mo.vstack([mo.md("# Archive research notebook"),path])
    return mo,json,Path,path
@app.cell
def _(mo,json,Path,path):
    rows=json.loads(Path(path.value).read_text()) if path.value else []
    counts={}
    for row in rows:
        if row.get("reviewed") is True and row.get("_status")=="published":
            s=row["sector"]
            counts[s]=counts.get(s,0)+1
    mo.ui.table([{"sector":k,"count":v} for k,v in sorted(counts.items())])
    return
if __name__=="__main__": app.run()
