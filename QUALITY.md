# Quality measurements

Before-and-after measures for the event bookings app. **Draft** is the original
AI-generated draft (commit `4d1b70f`, "Add event bookings"); **Now** is the code after
Labs 1 to 5.

| Measure | Draft | Now |
|---|---|---|
| Ruff lint findings | 1 | 0 |
| Files needing reformatting | 8 | 0 |
| Complexity of `book()` (radon cc) | 4 (A) | 4 (A) |
| Maintainability index of `bookings.py` (radon mi) | 68.00 | 70.89 |
| Test coverage of `app` | 88% | 88% |
| Mutation score of booking rules | 6 of 16 | 8 of 16 |
| Open defect issues | 1 | 1 |

The one open defect now is #9 (places left), which is fixed on this branch and closes
when it is merged.

## Interpretation

The clearest improvements are in code style: Ruff findings dropped from 1 to 0 and files
needing reformatting from 8 to 0, and the maintainability index of `bookings.py` rose slightly
from 68.00 to 70.89. Complexity (4, grade A) and coverage (88%) barely moved, and the mutation
score only rose from 6 to 8 of 16. The draft already had a good complexity score and high
coverage, yet it contained serious defects: overbooking, SQL injection, users cancelling other
people's bookings and a wrong places-left count. This shows these measures cannot be relied on
alone, because they say nothing about whether the code is correct or secure; the defects were
only found through inspection, failing tests, mutation testing and security scanning.
