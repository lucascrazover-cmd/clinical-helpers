"""
Lightweight gestational age and estimated due date (EDD) calculator.
Educational and workflow aid only — not a substitute for clinical judgment.
"""

from datetime import date, timedelta


def calculate_edd_from_lmp(lmp: date, cycle_length: int = 28) -> date:
    """Estimate due date (40 weeks / 280 days) using Naegele's rule adjusted for cycle length."""
    adjustment = cycle_length - 28
    return lmp + timedelta(days=280 + adjustment)


def gestational_age_from_lmp(lmp: date, reference_date: date | None = None) -> tuple[int, int]:
    """Return gestational age as (weeks, days) from the last menstrual period (LMP)."""
    ref = reference_date or date.today()
    total_days = (ref - lmp).days
    if total_days < 0:
        raise ValueError("Reference date cannot be earlier than LMP.")
    return divmod(total_days, 7)


def gestational_age_from_edd(edd: date, reference_date: date | None = None) -> tuple[int, int]:
    """Return gestational age as (weeks, days) based on a confirmed ultrasound EDD."""
    ref = reference_date or date.today()
    lmp_equivalent = edd - timedelta(days=280)
    return gestational_age_from_lmp(lmp_equivalent, reference_date=ref)


if __name__ == "__main__":
    sample_lmp = date.today() - timedelta(weeks=24, days=3)
    edd = calculate_edd_from_lmp(sample_lmp)
    weeks, days = gestational_age_from_lmp(sample_lmp)
    print(f"Sample LMP: {sample_lmp.isoformat()}")
    print(f"Estimated Due Date (EDD): {edd.isoformat()}")
    print(f"Gestational Age today: {weeks}w {days}d")
