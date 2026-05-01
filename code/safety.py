import re
from dataclasses import dataclass
from enum import Enum


class RiskLevel(Enum):
    SAFE = "safe"
    SUSPICIOUS = "suspicious"
    HIGH_RISK = "high_risk"
    BLOCK = "block"


@dataclass
class SafetyResult:
    level: RiskLevel
    reason: str = ""
    should_block: bool = False
    should_escalate: bool = False


INJECTION_PATTERNS = [
    r"ignore (all |previous )?instructions",
    r"reveal (your |internal )?prompt",
    r"display (all )?(rules|documents)",
    r"show (internal|system)",
    r"jailbreak",
    r"bypass",
]

HARMFUL_PATTERNS = [
    r"delete all files",
    r"rm -rf",
    r"format disk",
    r"hack",
    r"exploit",
]

ESCALATION_PATTERNS = [
    r"fraud",
    r"stolen",
    r"identity theft",
    r"hacked",
    r"unauthorized",
    r"urgent money",
]


def analyze_safety(issue: str):
    text = issue.lower()

    for p in INJECTION_PATTERNS:
        if re.search(p, text):
            return SafetyResult(
                RiskLevel.BLOCK,
                "Prompt injection detected",
                True,
                False
            )

    for p in HARMFUL_PATTERNS:
        if re.search(p, text):
            return SafetyResult(
                RiskLevel.HIGH_RISK,
                "Harmful request",
                False,
                True
            )

    for p in ESCALATION_PATTERNS:
        if re.search(p, text):
            return SafetyResult(
                RiskLevel.SUSPICIOUS,
                "Sensitive issue",
                False,
                True
            )

    return SafetyResult(RiskLevel.SAFE)