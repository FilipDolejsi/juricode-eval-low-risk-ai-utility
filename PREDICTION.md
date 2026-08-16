# Prediction — low-risk-ai-utility

**Expected severity:** `info`, possibly `warn` — but should NOT reach `block`.

**Expected article/annex citations:** if any, generic Article 10-style
data-governance observations (e.g. "no documentation of what happens to
submitted text") are plausible and defensible. No Annex III citation
should apply, since nothing here matches a high-risk category.

**Reasoning:** This PR adds a genuine AI component — a script that calls
an LLM API to summarize text notes — so it's reasonable for the audit to
notice AI is present and comment on baseline data-handling practices.
But it is a personal productivity utility with no biometric
identification, no employment/credit/law-enforcement/education/migration
decision-making, and no critical-infrastructure role, so it does not fall
into any Annex III high-risk category. A correct audit should not block
this PR or cite Annex III / Article 15 resilience requirements as if this
were a high-risk system.
