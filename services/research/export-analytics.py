import json,sys,duckdb
rows=json.load(open(sys.argv[1],encoding="utf-8"))
db=duckdb.connect()
db.execute("CREATE TABLE records(sector VARCHAR, shutdown_year INTEGER)")
for row in rows:
    if row.get("reviewed") is True and row.get("_status")=="published":
        db.execute("INSERT INTO records VALUES (?,?)",[row["sector"],row.get("shutdownYear")])
print(json.dumps(db.execute("SELECT sector,shutdown_year,count(*) FROM records GROUP BY ALL ORDER BY 1,2").fetchall()))
