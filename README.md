# Matrix Governance Core

Matrix is a governance layer for agentic workflows. An agent submits a proposal with the authority versions it used. Matrix checks those versions against current authority, verifies the proposal, and records a receipt when the governed operation completes.

## Run the example

Requires Python 3.10 or later. From the repository root:

```sh
python demo.py
```

The example changes a spending limit after an agent prepares a proposal. Matrix rejects the stale proposal, rejects an over-limit proposal under current policy, then accepts a verified rerun. Resubmitting the completed proposal returns the same receipt.

The reference core uses one in-memory authority and a simulated local effect. It assumes the authority controls the effect path and chooses the required policy dependency. Production integrations need durable state and a separately mediated dispatch and completion path for external effects.

## Research papers

1. [Correct Is Not Governed: Provenance Integrity in Agentic Workflows](https://arxiv.org/abs/2608.12761)
2. [Governance Records as Supervision: Verifier-Selected Self-Training for Structured Workflow Repair](https://arxiv.org/abs/2608.18324v2)
3. [Change-Provenant Supervision: Governing Learned Artifacts Under Policy Change](https://arxiv.org/abs/2609.28574)
4. [Authority at Commit Time: Reject-and-Rerun Semantics for Governed Agentic Systems](https://arxiv.org/abs/2609.31490)

## License

[Apache License 2.0](LICENSE)
