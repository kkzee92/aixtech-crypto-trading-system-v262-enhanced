"""Deterministic risk gate (v262)."""

from typing import Any, Dict, List, Tuple

class RiskGate:
    def evaluate(self, signal: Dict[str, Any], portfolio: Dict[str, Any], market: Dict[str, Any]) -> Tuple[bool, List[str]]:
        reasons = []
        if signal.get("action") == "hold":
            return True, []
        if market.get("anomaly_score", 0) > 0.3:
            reasons.append("High anomaly score")
        if market.get("adx", 0) < 18 and signal.get("action") == "buy":
            reasons.append("Low ADX strength")
        if market.get("elder_bull", 0) < 0 and signal.get("action") == "buy":
            reasons.append("Negative Elder Ray bull power")
        if portfolio.get("current_heat", 0) > 0.2:
            reasons.append("High portfolio heat")
        approved = len(reasons) == 0
        return approved, reasons
