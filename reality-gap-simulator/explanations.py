"""
explanations.py

This module generates human-readable explanations
for why a reality gap exists based on input factors.
"""


def generate_explanation(difficulty, effort, consistency, distractions):
    """
    Generates explanation statements describing
    factors contributing to the reality gap.
    """

    reasons = []

    # Difficulty explanation
    if difficulty == "High":
        reasons.append(
            "High difficulty increases cognitive load and learning time."
        )
    elif difficulty == "Medium":
        reasons.append(
            "Moderate difficulty requires steady effort to avoid delays."
        )

    # Effort explanation
    if effort == "Low":
        reasons.append(
            "Low daily effort limits progress and extends completion time."
        )
    elif effort == "Medium":
        reasons.append(
            "Moderate effort may be insufficient for ambitious timelines."
        )

    # Consistency explanation
    if consistency == "Low":
        reasons.append(
            "Low consistency introduces breaks that slow momentum."
        )
    elif consistency == "Medium":
        reasons.append(
            "Inconsistent routines reduce long-term productivity."
        )

    # Distraction explanation
    if distractions == "High":
        reasons.append(
            "High distractions frequently interrupt focused work."
        )
    elif distractions == "Medium":
        reasons.append(
            "Moderate distractions reduce effective working time."
        )

    if not reasons:
        reasons.append(
            "Current conditions support realistic expectations."
        )

    return reasons
