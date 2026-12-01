# Release candidate checkpoint

Run 46596178162 confirms dependency installation and Payload import map generation passed, frontend job passed, and editorial typecheck failed with TS2322 in the public read access query. Explicitly type the access return as boolean | Where and contextually check the query. This retains both published and reviewed conditions. PostgreSQL integration run 46596273770 was still in progress at inspection. New CI is required. No production release, lockfiles or migration approval yet.
