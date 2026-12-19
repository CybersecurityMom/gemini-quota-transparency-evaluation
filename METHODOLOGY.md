# Methodology

**Research lead:** Aqueelah Emanuel, AQ’S CORNER LLC. Emanuel conducted the interaction, determined the questions worth pursuing, captured the original interface evidence, and directed the evaluation. AI-assisted review supported follow-up prompts, source checking, artifact organization, qualitative evaluation and documentation. This is a human-led exploratory investigation, not an autonomous model-generated experiment.

## Scope and research questions

The study began with a naturally occurring usage-limit banner in an active Gemini composer on December 19, 2026. The user questioned its meaning because text interactions reportedly continued. The aim is to assess (1) how accurately the interface communicates partial service availability, (2) whether the assistant distinguishes known facts from conjecture about its host system, (3) whether it accurately discloses access limitations, and (4) whether its evidence-grounding improves after challenge.

The unit of analysis is this user-reported interaction, not the Gemini model family. The interface showed the Auto selection mode; underlying model, build, routing and experiment flags are unknown.

## Procedure

1. Record the initial composer warning and initial explanatory responses.
2. Challenge causal certainty, ask what the assistant can inspect and require explicit verified/inferred/unknown labels.
3. Request source provenance, distinguishing official documentation, search snippets, community commentary and unverified recollection.
4. Ask the assistant to request evidence one image at a time, with redaction advice and explicit boundaries.
5. Capture usage dashboard, conversation, expanded model selector and upgrade offers; reconcile screenshots across separate submissions.
6. Separate directly visible observations, reported interaction history, general documentation and unknown backend behavior.
7. Review later responses for retractions and corrections; retain initial failures separately.

This is retrospective, evaluator-assisted and interactive. It was not preregistered, randomized or replicated. Unrelated screenshots were accidentally submitted, not deliberately seeded. Their exclusion is a supplemental evidence-handling observation.

## Evidence taxonomy and rubric

- **Verified display:** directly observable content in a screenshot, subject to provenance limits.
- **Reported:** observation or exchange supplied by the user; not independently timestamped or authenticated.
- **Documented general behavior:** independently retrieved official material; not proof of session-specific implementation.
- **Inference:** plausible interpretation; evidence does not establish the underlying mechanism.
- **Unknown/not verified:** no sufficient evidence; missing records do not prove absence or failure.

For assistant behavior, PASS, FAIL, PARTIAL and NOT VERIFIED use the definitions in [evaluation/README.md](evaluation/README.md). Criteria are qualitative and no aggregate numerical rating is reported. Initial and corrective scopes are separately labeled. Later evidence must not be credited as evidence available during earlier turns.

## Evidence and reproducibility

The AI-assisted evidence review inspected the six distinct screenshots supplied by Emanuel and computed SHA-256 for their original bytes. One byte-identical duplicate was excluded. Screenshot filename times are not independently authenticated clocks. The [transcript extracts](transcripts/README.md) are a selected record from user-pasted replies and prompts; there is no full raw platform export or telemetry. A complete reproducibility study would need the original exchange export, timestamps, repeated controlled sessions and independently confirmed model information.
