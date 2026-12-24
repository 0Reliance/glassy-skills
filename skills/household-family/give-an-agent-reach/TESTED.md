# Evidence — Give an agent reach

**Status:** draft / HOLD.
**Product review date:** 2026-11-27.
**Execution:** NOT RUN. Current product documentation/source was reviewed; no live multiuser run or target-user observation is claimed.

## First-run cases
Reach-only key performs group action and refuses admin tools · member key cannot receive admin reach · admin key records agent+admin in audit · human-gated actions remain requests · revocation/owner-role change removes reach.

## Required evidence
Use a fresh licensed People rig or paired-instance fixture with newly created neutral people/data, never restored personal content. Record current revision/capabilities, exact actor and reach, artifact links, permissions/refusals, audit/sync evidence, time, accessibility observations, and cleanup. Compare with-skill against no skill or the previous version for the agent route.

No publication, real-person, or successful-outcome claim is attached to this draft.

## Studio run, 2026-12-23 (configuration & UI check)
On a self-hosted test Glassy (Glassy 2.82.2, made-up four-person household), created two named keys on the admin seat: one with `reach` + `serve-members` (`admin reach` off) and one with `reach` + `admin reach` on, and verified both states displayed accurately in **People → Agents** and logged to the activity table. Not run: live adversarial refusal-call sweep from a separate member key or real-household use.
