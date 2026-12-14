"""In-memory authority for a simulated, policy-governed expense ledger."""

from dataclasses import dataclass
from threading import Lock


@dataclass(frozen=True)
class Proposal:
    effect_id: str
    policy_version: int
    amount_cents: int


@dataclass(frozen=True)
class Receipt:
    proposal: Proposal


@dataclass(frozen=True)
class Verdict:
    status: str
    receipt: Receipt | None = None


class Authority:
    def __init__(self, limit_cents: int):
        self._lock = Lock()
        self._policy_version = 1
        self._limit_cents = limit_cents
        self._ledger: dict[str, Receipt] = {}

    def snapshot(self) -> tuple[int, int]:
        with self._lock:
            return self._policy_version, self._limit_cents

    def amend_limit(self, limit_cents: int) -> None:
        with self._lock:
            self._limit_cents = limit_cents
            self._policy_version += 1

    def submit(self, proposal: Proposal) -> Verdict:
        with self._lock:
            prior = self._ledger.get(proposal.effect_id)
            if prior is not None:
                if prior.proposal != proposal:
                    return Verdict("REJECT-ID-CONFLICT")
                return Verdict("COMPLETED", prior)
            if proposal.policy_version != self._policy_version:
                return Verdict("REJECT-STALE")
            if not proposal.effect_id or not 0 < proposal.amount_cents <= self._limit_cents:
                return Verdict("REJECT-VERIFY")

            # The ledger entry is both the simulated effect and its receipt.
            receipt = Receipt(proposal)
            self._ledger[proposal.effect_id] = receipt
            return Verdict("COMPLETED", receipt)
