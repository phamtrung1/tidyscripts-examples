"""Why computed prices can look 'changed' when they are not."""
import math
typed = 0.30            # price typed into the new sheet
computed = 0.10 + 0.20  # same price computed by a formula elsewhere
print(f"typed == computed      -> {typed == computed}   ({computed!r})")
print(f"round(..., 2) equal    -> {round(typed, 2) == round(computed, 2)}")
print(f"math.isclose(...)      -> {math.isclose(typed, computed)}")
