from queue_lens.classifier import rank_ticket


def test_outage_is_urgent() -> None:
    result = rank_ticket("T-1", "Production outage in EU")
    assert result.priority == 3
    assert result.reason == "critical keyword"


def test_vip_precedes_refund() -> None:
    result = rank_ticket("T-2", "Please issue a refund", vip=True)
    assert result.priority == 2
    assert result.reason == "vip customer"
