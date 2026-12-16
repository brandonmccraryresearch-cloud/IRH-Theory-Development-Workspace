# Run-50 corrections log (corrections from 172)

## C172 (2026-12-16, from FP review §4 item 10, close-report writer logged)
- **Finding:** `exp/REPORT_5008.md` line 4 reads "log/L rival lin 0.0218 quad 0.0152 (error >sigma*=0.005519)". The parenthetical holds for the linear leg ($|0.0218-0.01|=0.0118>0.005519$) but is false for the quadratic leg: $|0.0152-0.01|=0.0052<\sigma^*=0.005519$ (`coord/fp/FP_REVIEW.md` lines 543–545).
- **Ruling:** ACCEPT (record correction only). L50-08 estimator-route KILL unaffected: it rests also on sign flips (1/L+1/L² lin $-0.0083$; exp rival lin $-0.0237$, quad $-0.0134$) and on the zero-degrees-of-freedom design-size point (three $L$ values + quadratic = exact interpolation; AS50-09). No verdict, grade, or recount (90/45/27/14/4) changes.
- **Status:** logged; REPORT_5008 left as filed (append-only); do not quote the inequality for the quad leg. Copy to IRH repo `programme/RECORD_FIXES_run50.md` at the close coordinator's run50/record-end branch push.
