"""Does this match what you're seeing?  —  sf-smartmoat symptom reproduction.

    python -m pytest tests/test_symptoms.py -q
    python tests/test_symptoms.py

Uses the real public API on small example inputs you can edit to match your own case.
"""
import sf_smartmoat.core as sm

def check_symptom_role_exposure_is_quantified():
    """SYMPTOM: you don't know which tasks are most exposed to AI."""
    s = sm.score("paralegal")
    assert 0.0 <= s.exposure <= 1.0 and 0.0 <= s.moat <= 1.0
    return s

def check_symptom_you_get_a_plan_not_just_a_number():
    """SYMPTOM: a score with no 'what do I do about it'."""
    s = sm.score("paralegal")
    p = sm.plan(s)
    assert p is not None
    return p


# --- pytest entry points (assertions live in the check_* functions above) ---
def test_symptom_role_exposure_is_quantified():
    check_symptom_role_exposure_is_quantified()
def test_symptom_you_get_a_plan_not_just_a_number():
    check_symptom_you_get_a_plan_not_just_a_number()


if __name__ == "__main__":
    print("=" * 72)
    print("sf-smartmoat — do these symptoms match yours?")
    print("=" * 72)
    s = check_symptom_role_exposure_is_quantified()
    print("\n[1] 'Which of my tasks can AI already take?'")
    print(f"    score('paralegal') -> exposure={s.exposure}  moat={s.moat}  percentile={s.percentile}")
    p = check_symptom_you_get_a_plan_not_just_a_number()
    print("\n[2] 'A number with no plan is useless.'")
    print(f"    plan(score) -> {str(p)[:100]}")
    print("\nEdit the inputs above to match your own case and re-run.")
    print("ALL CHECKS PASSED - demonstrated on these example inputs.")
    print("(The control fired on these cases; engineering validity, not a field-efficacy claim.)")
