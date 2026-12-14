from matrix_core import Authority, Proposal


def main() -> None:
    authority = Authority(limit_cents=10_000)
    version, _ = authority.snapshot()
    original = Proposal("expense-1", version, 8_000)
    authority.amend_limit(5_000)

    stale = authority.submit(original)
    assert stale.status == "REJECT-STALE"
    print(stale.status)

    version, limit = authority.snapshot()
    over_limit = authority.submit(Proposal(original.effect_id, version, original.amount_cents))
    assert over_limit.status == "REJECT-VERIFY"
    print(over_limit.status)

    rerun = Proposal(original.effect_id, version, limit)
    completed = authority.submit(rerun)
    assert completed.status == "COMPLETED"
    assert completed.receipt is not None
    assert authority.submit(rerun) == completed
    assert authority.submit(Proposal(rerun.effect_id, version, 1)).status == "REJECT-ID-CONFLICT"
    print(completed)


if __name__ == "__main__":
    main()
