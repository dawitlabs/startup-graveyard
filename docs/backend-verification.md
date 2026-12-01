# Backend verification

CI now provisions disposable PostgreSQL 16 and executes Payload local API integration assertions for publication requirements, public draft exclusion and unauthorized source writes. Fixtures are synthetic and confined to CI. This exercises development schema initialization, not production migrations or HTTP authentication. The previous dependency correction is still awaiting CI confirmation. No lockfiles, production database changes or deployment performed.
