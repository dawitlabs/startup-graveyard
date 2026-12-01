# Reproducible builds

The manual Generate dependency lockfiles workflow produces three npm lockfiles without executing dependency lifecycle scripts or granting repository write permissions. Review and commit generated files before release. CI uses npm ci when a lockfile exists; otherwise npm install remains a temporary fallback. This checkpoint does not claim lockfiles have been generated or committed. Review npm audit and licenses before promotion. Production migrations and live preview remain pending.
