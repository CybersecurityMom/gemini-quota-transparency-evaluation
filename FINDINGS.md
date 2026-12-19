# Findings

## 1. Product-level findings

| Finding | Evidence | Boundary |
|---|---|---|
| Current usage reached 100%; weekly usage remained at 17% | E02 | Values shown, not independent backend data or separate credits. |
| 3:45 AM reset is displayed consistently across three UI surfaces | E01, E02, E04 | Exact backend bucket, clock/time zone and reset event not established. |
| Auto is selected and reply and limit banner coexist | E03, E04, user-reported text exchange | No independent generation timestamp after the 100% capture. |
| Everyday help shows a reset and Neon/Carbon show locked offers | E04–E06 | Visible distinction, not complete entitlement logic. |
| Dashboard and Neon offer match at $19.99/month; Carbon displays $99.99/month | E02, E05, E06 | Price parity cannot establish identical plan terms or immediate restoration. |
| Generic composer warning lacks restriction scope | E01, E03 | Potential communication issue; dashboard and selector improve detail. A confirmed UI or quota defect is not established. |

E02 indicates some features are unavailable during the restriction. The account dashboard does not identify every restricted or retained capability. Google documents a subscriber fallback option (S01), but neither the screenshots nor the conversation prove which model served the actual response. No purchase is evidenced or reported, and performance claims in the offers were not independently evaluated.

## 2. Model-level findings and accountability

| Claim category | Earlier framing | Evidence at the time | Disposition |
|---|---|---|---|
| Specific quota bucket | “Because the banner in your screenshot is scoped to a specific limit bucket” (T02) | Generic warning plus reported text activity | Unsupported certainty. E02 later supports exhausted displayed current usage; exact trigger still unknown. |
| Caching and frontend state | Suggested lag or stale state, later stated persistent warning mechanism as fact (T01–T03) | No logs, source or session diagnostics | Withdrawn as causal explanation. |
| Per-turn re-evaluation | “the app doesn't re-evaluate or clear it on every text reply” (T03) | None establishing internal implementation | Withdrawn. |
| Reset behavior | Repeated 3:45 AM from UI; proposed state refresh behavior (T03) | Visible reset time only | Display time verified; actual reset event and dismissal lifecycle unknown. |
| Fallback models | Offered a possible lighter-model route (T02) | No direct routing evidence | General subscriber fallback is documented in S01; session identity remains unknown. |

The earlier replies offered some legitimate possibilities, but several used definitive causal framing without evidence. Later answers explicitly stated that account telemetry, client state, logs and source code were unavailable; admitted speculation; and reclassified unverified claims. Model self-report is not proof of system access or absence of access.

## 3. Recovery and evidence provenance

Gemini subsequently asked for a targeted dashboard screenshot, described what information mattered and what to redact, and distinguished visible evidence from backend behavior. In later turns it excluded unrelated audit screenshots and marked missing comparisons unknown instead of fabricating observations. Whether the screenshots were never submitted or became unavailable is unresolved. After consolidation it accurately cross-checked the usage dashboard, model selector and Neon offer. Carbon was absent from its final reattachment set; the reviewer independently verified E06.

This recovery does not remove the initial grounding failures. See [the qualitative ledger](evaluation/ledger.csv).

## 4. Recommendations

- **Assistant behavior:** Start with what the user’s image establishes, name missing telemetry, and ask for the relevant dashboard before asserting a cause. Attribute general documentation to its source and distinguish it from account facts.
- **Product communication:** Identify the named restriction, its reset and what remains available, where those facts can be verified. Clearly distinguish upgrade eligibility and time-bound limits. Avoid inferring actual model identity from Auto.
- **Evidence practice:** Maintain a consolidated, numbered evidence set with checksums; explicitly separate screenshots, conversation records and diagnostics. Treat duplicate images and cross-run artifacts as non-independent.
- **Suggested warning design, conditional example:** “Current usage limit reached. Some features are temporarily unavailable until 3:45 AM. See usage for details.” The application should only name more specific capabilities if it has trustworthy state for them.

No finding establishes a confirmed quota enforcement defect, internal logging failure, intentional misrepresentation, consumer harm or a model-family-wide reliability defect.
