"""
simulator.py

This module contains the core logic for simulating
the gap between human expectations and realistic outcomes.
"""


def map_level(level):
    """
    Converts qualitative levels to numerical values
    """
    mapping = {
        "Low": 1,
        "Medium": 2,
        "High": 3
    }
    return mapping.get(level, 2)


def simulate_reality_gap(expected_days, difficulty, effort, consistency, distractions):
    """
    Simulates best, realistic, and worst case outcomes
    based on heuristic risk modeling.
    """

    # Convert qualitative inputs to numeric values
    difficulty_val = map_level(difficulty)
    effort_val = map_level(effort)
    consistency_val = map_level(consistency)
    distractions_val = map_level(distractions)

    # ---------------- BASE MULTIPLIER ----------------
    # Difficulty increases time
    difficulty_factor = 1 + (difficulty_val - 1) * 0.3

    # Effort reduces time
    effort_factor = 1 - (effort_val - 1) * 0.15

    # Consistency reduces uncertainty
    consistency_factor = 1 - (consistency_val - 1) * 0.2

    # Distractions increase time
    distraction_factor = 1 + (distractions_val - 1) * 0.25

    # ---------------- CASE CALCULATIONS ----------------
    best_case = int(expected_days * difficulty_factor * effort_factor)

    realistic_case = int(
        expected_days
        * difficulty_factor
        * effort_factor
        * distraction_factor
        / consistency_factor
    )

    worst_case = int(
        realistic_case * (1.3 + (distractions_val * 0.1))
    )

    # Ensure logical ordering
    best_case = max(best_case, expected_days)
    realistic_case = max(realistic_case, best_case)
    worst_case = max(worst_case, realistic_case)

    # ---------------- GAP ANALYSIS ----------------
    gap_ratio = realistic_case / expected_days

    if gap_ratio <= 1.2:
        gap_level = "LOW"
    elif gap_ratio <= 2:
        gap_level = "MEDIUM"
    else:
        gap_level = "HIGH"

    # ---------------- SUGGESTIONS ----------------
    suggestions = []

    if difficulty_val == 3:
        suggestions.append("Break the goal into smaller, manageable phases.")

    if effort_val == 1:
        suggestions.append("Increase daily effort or allocate fixed study/work slots.")

    if consistency_val == 1:
        suggestions.append("Improve consistency by setting non-negotiable routines.")

    if distractions_val == 3:
        suggestions.append("Reduce distractions by limiting notifications and interruptions.")

    if not suggestions:
        suggestions.append("Current plan is realistic. Maintain discipline and momentum.")

    return {
        "best_case": best_case,
        "realistic_case": realistic_case,
        "worst_case": worst_case,
        "gap_level": gap_level,
        "suggestions": suggestions
    }
