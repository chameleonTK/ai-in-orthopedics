"""Illustrate how prevalence changes predictive values at fixed test accuracy."""

from fractions import Fraction


def metrics(tp, fn, fp, tn):
    return {
        "sensitivity": Fraction(tp, tp + fn),
        "specificity": Fraction(tn, tn + fp),
        "ppv": Fraction(tp, tp + fp),
        "npv": Fraction(tn, tn + fn),
    }


for label, counts in [
    ("10% prevalence", (90, 10, 90, 810)),
    ("50% prevalence", (450, 50, 50, 450)),
]:
    result = metrics(*counts)
    print(f"{label}: TP={counts[0]} FN={counts[1]} FP={counts[2]} TN={counts[3]}")
    print(" ".join(f"{key}={100 * float(value):.2f}%" for key, value in result.items()))
