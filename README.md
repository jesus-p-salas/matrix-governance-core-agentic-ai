# Matrix Governance Core

**A reference implementation for governing what AI agents are allowed to commit.**

[![Core checks](https://github.com/jesus-p-salas/matrix-governance-core-agentic-ai/actions/workflows/checks.yml/badge.svg)](https://github.com/jesus-p-salas/matrix-governance-core-agentic-ai/actions/workflows/checks.yml)
[![Apache 2.0 license](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)

An agent prepares an $80 expense while policy allows $100. Before it submits, the limit drops to $50. Matrix checks the policy version at submission, rejects the stale proposal, and lets the agent replan against the new limit. The approved expense gets a receipt that can be retrieved on retry.

## How a proposal becomes a completed effect

```mermaid
flowchart LR
    A["Agent prepares proposal"] --> B{"Policy version current?"}
    B -- No --> C["Reject stale · refresh and rerun"]
    C --> A
    B -- Yes --> D{"Proposal passes policy?"}
    D -- No --> E["Reject verification"]
    D -- Yes --> F["Record effect and receipt"]
```

The agent runtime prepares proposals. The authority service owns validation, the simulated expense ledger, and completion receipts. The core serializes policy updates and submissions within a single process.

## Run the example

Requires Python 3.10 or later. From the repository root:

```sh
python demo.py
```

| Submission | Decision |
| --- | --- |
| $80 under the superseded policy | `REJECT-STALE` |
| $80 under the current $50 limit | `REJECT-VERIFY` |
| Revised $50 proposal under current policy | `COMPLETED` with a receipt |
| Exact retry of the completed proposal | Original receipt |
| Different proposal reusing the completed effect ID | `REJECT-ID-CONFLICT` |

Start with [the demo](demo.py) for the full sequence or [the core](matrix_core.py) for the admission rules. Run the checks locally with `python -m unittest -v`.

The reference core uses one in-memory authority and a simulated local effect. It assumes the authority controls the effect path and chooses the required policy dependency. Production integrations need durable state and a separately mediated dispatch and completion path for external effects.

## Research papers

| Paper | Research question |
| --- | --- |
| [Correct Is Not Governed: Provenance Integrity in Agentic Workflows](https://arxiv.org/abs/2608.12761) | What evidence establishes that a correct result was produced under the right authority? |
| [Governance Records as Supervision: Verifier-Selected Self-Training for Structured Workflow Repair](https://arxiv.org/abs/2608.18324v2) | Can verifier-admitted outputs train a model to repeat a capability more reliably? |
| [Change-Provenant Supervision: Governing Learned Artifacts Under Policy Change](https://arxiv.org/abs/2609.28574) | How should learned artifacts be revalidated when policy changes? |
| [Authority at Commit Time: Reject-and-Rerun Semantics for Governed Agentic Systems](https://arxiv.org/abs/2609.31490) | Where should current authority be enforced before an agent's work takes effect? |

The expense demo illustrates the commit-time rule from Paper 4. The papers describe the broader research program and its experiments.

## License

[Apache License 2.0](LICENSE)
