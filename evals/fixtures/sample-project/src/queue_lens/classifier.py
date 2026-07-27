from dataclasses import dataclass


@dataclass(frozen=True)
class RankedTicket:
    ticket_id: str
    priority: int
    reason: str


def rank_ticket(ticket_id: str, text: str, vip: bool = False) -> RankedTicket:
    """Rank one ticket from 0 (routine) to 3 (urgent)."""
    normalized = text.lower()
    if "outage" in normalized or "security" in normalized:
        return RankedTicket(ticket_id, 3, "critical keyword")
    if vip:
        return RankedTicket(ticket_id, 2, "vip customer")
    if "refund" in normalized:
        return RankedTicket(ticket_id, 1, "refund request")
    return RankedTicket(ticket_id, 0, "routine")
