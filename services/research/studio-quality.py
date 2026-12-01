import sys,json
import polars as pl
rows=json.load(open(sys.argv[1],encoding="utf-8"))
frame=pl.DataFrame(rows,schema={"name":pl.String,"slug":pl.String,"sector":pl.String},strict=False)
print(frame.group_by("slug").len().filter(pl.col("len")>1).write_json())
