import unittest

from matrix_core import Authority, Proposal


class AuthorityTests(unittest.TestCase):
    def test_policy_change_requires_verified_rerun(self):
        authority = Authority(10_000)
        version, _ = authority.snapshot()
        original = Proposal("expense-1", version, 8_000)
        authority.amend_limit(5_000)
        self.assertEqual(authority.submit(original).status, "REJECT-STALE")

        version, limit = authority.snapshot()
        self.assertEqual(
            authority.submit(Proposal("expense-1", version, 8_000)).status,
            "REJECT-VERIFY",
        )
        rerun = Proposal("expense-1", version, limit)
        verdict = authority.submit(rerun)
        self.assertEqual(verdict.status, "COMPLETED")
        self.assertIsNotNone(verdict.receipt)
        self.assertEqual(verdict.receipt.proposal, rerun)

    def test_exact_retry_returns_original_receipt_after_policy_change(self):
        authority = Authority(5_000)
        version, _ = authority.snapshot()
        proposal = Proposal("expense-1", version, 4_000)
        completed = authority.submit(proposal)
        authority.amend_limit(1_000)
        self.assertEqual(completed.status, "COMPLETED")
        self.assertEqual(authority.submit(proposal), completed)

    def test_completed_effect_id_rejects_conflicting_payload(self):
        authority = Authority(5_000)
        version, _ = authority.snapshot()
        self.assertEqual(
            authority.submit(Proposal("expense-1", version, 4_000)).status,
            "COMPLETED",
        )
        self.assertEqual(
            authority.submit(Proposal("expense-1", version, 3_000)).status,
            "REJECT-ID-CONFLICT",
        )
