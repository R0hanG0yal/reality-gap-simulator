"""
Reality Gap Simulator
Simple & Reliable Main File
"""

from simulator import simulate_reality_gap
from risk_model import assess_risk
from explanations import generate_explanation


def choose_option(title, options):
    print("\n" + title)
    for i, opt in enumerate(options, start=1):
        print(f"{i}. {opt}")

    while True:
        choice = input("Enter number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        print("Invalid input. Try again.")


def main():
    print("\n" + "=" * 50)
    print("REALITY GAP SIMULATOR")
    print("=" * 50)

    goal = choose_option(
        "Select Goal Type:",
        ["Learning", "Project", "Exam Preparation", "Habit Building"]
    )

    expected_days = int(input("\nExpected duration (days): "))

    difficulty = choose_option(
        "Difficulty Level:",
        ["Low", "Medium", "High"]
    )

    effort = choose_option(
        "Daily Effort Level:",
        ["Low", "Medium", "High"]
    )

    consistency = choose_option(
        "Consistency Level:",
        ["Low", "Medium", "High"]
    )

    distractions = choose_option(
        "Distraction Level:",
        ["Low", "Medium", "High"]
    )

    print("\nRunning simulation...\n")

    simulation = simulate_reality_gap(
        expected_days,
        difficulty,
        effort,
        consistency,
        distractions
    )

    risk = assess_risk(
        difficulty,
        effort,
        consistency,
        distractions
    )

    reasons = generate_explanation(
        difficulty,
        effort,
        consistency,
        distractions
    )

    print("=" * 50)
    print("RESULTS")
    print("=" * 50)

    print(f"Goal Type        : {goal}")
    print(f"Expected Days   : {expected_days}")

    print("\nSimulated Outcomes:")
    print(f"Best Case       : {simulation['best_case']} days")
    print(f"Realistic Case  : {simulation['realistic_case']} days")
    print(f"Worst Case      : {simulation['worst_case']} days")

    print(f"\nReality Gap     : {simulation['gap_level']}")
    print(f"Risk Score     : {risk['risk_score']} / 100")
    print(f"Risk Level     : {risk['risk_level']}")

    print("\nWhy this happens:")
    for r in reasons:
        print(f"- {r}")

    print("\nSuggestions:")
    for s in simulation["suggestions"]:
        print(f"- {s}")

    input("\nPress ENTER to exit...")


if __name__ == "__main__":
    main()
