---
name: local-model-delegation
description: Evaluate when and how user-authorized subtasks can be offloaded to a local model server while keeping high-consequence engineering, architecture and independent review on frontier models. Use when a local server such as oMLX or MLX is available and token cost, privacy or offline execution matters.
metadata:
  kind: instruction
  surface: skill
---
# Local-model delegation

A local model server running on developer hardware (such as `omlx-server`
or `mlx_lm.server`) eliminates per-token API spend and keeps private
files off third-party clouds, but carries real costs: slower latency
under load, higher error rates on multi-step tool use and heavy unified
memory and CPU contention on the host machine. Use this skill to frame
proposals and guardrails for user-authorized local subtasks without
degrading output quality or active host workloads.

Under the [role limits](execution.json), `HELP_HUMAN`, `HELPS_HUMANS`,
`WORKING_ITEMS` and `TASK` may consult these criteria within their
assignment (`INTERLOCUTOR` is excluded). The user selects models and
reasoning effort for the session and its delegates; if a selected local
server or model is unavailable, report it and leave the choice with the
user. Files, skills and workflows never choose silent model substitutes,
and selecting this skill grants no network, host or tool permission.

## Check preconditions before offloading

Verify three conditions before proposing or sending work to a
user-selected local endpoint:

1. **Read-only availability and exact model identity:** Inspect server
   status and loaded model identity read-only (for example on
   `127.0.0.1:8000`) without sending requests that name a different
   model and could trigger an on-demand model swap that evicts or aborts
   an active local job. If the user-selected checkpoint is unavailable,
   stop and report to the user rather than substituting another model.
2. **Host load and memory headroom:** Check whether the host is already
   saturated by another batch workload (such as PDF/VLM page extraction
   or large builds) or constrained on unified memory. On a loaded host,
   queuing extra local inference slows both workloads without saving wall
   time.
3. **Output verifiability and isolation:** Ensure the delegated output
   can be checked mechanically (schema validation, exact source
   citation, deterministic diff or solver verification) or triaged
   safely as advisory draft data. Compute batch counts and rollups
   deterministically in code (not in local-model prose), and run bulk
   log or transcript workers without tool or write permissions to
   isolate untrusted input.

## Routing boundary: what to propose locally vs. keep on frontier models

| Task class | Candidate for user-authorized local routing? | Required guardrail |
|---|---|---|
| **Bulk log or CI failure triage** | Yes, when authorized and host has headroom | Require exact file paths, line numbers or error signatures; run without write/tool permissions; verify cited lines before acting |
| **Offline or private-data extraction** (client docs, PDFs, local-first records) | Yes (preferred when cloud upload is disallowed and authorized) | Keep inputs local; cross-check extracted numbers and citations against source bytes |
| **Overnight session/transcript scanning** (e.g. feeding [slop-audit](../slop-audit/SKILL.md)) | Yes, as authorized low-priority batch work | Treat findings as candidates; compute counts in code; confirm every proposed rule or eval against current `main` |
| **Simple bounded tool workflows** (validated against local trials) | Only with a user-selected benchmarked model and explicit refusal handling | Display deterministic solver/tool values separately from model prose; verify no fabricated defaults |
| **Architecture, security boundaries, complex refactors** | **No** | Keep on frontier models under normal project governance |
| **Independent review ([conduct-independent-review](../conduct-independent-review/SKILL.md))** | **No** | Never delegate independent review judgments—or pre-filtering/summarization that substitutes for direct frontier inspection of the reviewed change—to a weaker local checkpoint |

As an illustration of why mechanical boundaries matter, in a bounded
offline calculation workflow a mid-sized quantized local model can invoke
an external solver accurately yet still introduce verbal slips in its
prose explanations or solve with a guessed default when an input is
missing. Separating deterministic tool output from model narration and
validating required inputs in code turns that failure mode from a silent
hazard into a catchable boundary. Specific throughput, accuracy and
refusal rates depend on the exact model checkpoint, prompt wrapper and
hardware load and remain untested until measured on the target workflow.

## What following this method can still miss

Local models frequently hallucinate section numbers, omit edge-case
conditions when context grows long or silently skip items in large
batches while returning valid JSON. Never trust unverified prose claims
or counts from a local pass: assert item coverage mechanically, verify
every citation against the source file and escalate ambiguous cases back
to the primary agent or owner. If a local batch stalls or overheats the
host, stop submitting new requests, record completed vs. remaining items
and report what remains unprocessed.
