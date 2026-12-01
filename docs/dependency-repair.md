# Dependency repair

Run 46595983719: frontend job passed, editorial npm install failed with ERESOLVE. Payload Next 3.94.2 explicitly accepts Next >=16.4.5 <17; previous range resolved to unsupported 15.5.29. Align Payload packages at 3.94.2 and move editorial Next to ^16.4.5. No force or legacy-peer-deps. New CI must confirm install, import map and typecheck. Lockfiles and database integration remain outstanding.
