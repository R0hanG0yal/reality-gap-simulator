"""
risk_model.py

This module evaluates how risky a plan is based on
human factors such as difficulty, effort, consistency,
and distractions.

It outputs a numerical risk score and a qualitative risk level.
"""


def map_level(level):
    """
    Maps qualitative levels to numeric scores.
    """
    mapping = {
        "Low": 1,
        "Medium": 2,
        "High": 3
    }
    return mapping.get(level, 2)


def calculate_risk_score(difficulty, effort, consistency, distractions):
    """
    Calculates a risk score (0–100) based on heuristic weights.
    Higher score = higher chance of expectation failure.
    """

    d = map_level(difficulty)
    e = map_level(effort)
    c = map_level(consistency)
    x = map_level(distractions)

    # Risk contributors
    difficulty_risk = d * 15
    distraction_risk = x * 20

    # Risk reducers
    effort_reduction = e * 10
    consistency_reduction = c * 15

    # Raw score
    score = difficulty_risk + distraction_risk
    score -= (effort_reduction + consistency_reduction)

    # Clamp score between 0 and 100
    score = max(0, min(100, score))

    return score


def classify_risk(score):
    """
    Converts numerical risk score into qualitative level.
    """

    if score < 30:
        return "LOW"
    elif score < 60:
        return "MEDIUM"
    else:
        return "HIGH"


def assess_risk(difficulty, effort, consistency, distractions):
    """
    Main public function used by other modules.
    Returns both score and risk level.
    """

    score = calculate_risk_score(
        difficulty,
        effort,
        consistency,
        distractions
    )

    level = classify_risk(score)

    return {
        "risk_score": score,
        "risk_level": level
    }
